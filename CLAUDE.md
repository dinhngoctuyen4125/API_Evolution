# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Tổng quan

Pipeline nghiên cứu theo dõi quá trình tiến hóa của các cặp API deprecated → replacement (145 cặp, khai báo trong `data/api_mapping_pairs.json`) trên 8 thư viện Python: numpy, pandas, pytorch, scikit-learn, scipy, seaborn, tensorflow, transformers. Kết quả cuối là đường tiến hóa theo version của từng cặp và các mốc version gán cho từng mẫu gọi API trong `data/icsme_data/O.json` (API cũ) và `U.json` (API thay thế).

README.md có mục riêng cho từng bước (lệnh, schema output, ngoại lệ đã xử lý tay); đọc mục của bước đang sửa thay vì cả file.

## Môi trường và lệnh

- Môi trường conda `api_crawl` (Python 3.10), xem README §Chuẩn bị môi trường. `requirements.txt` chỉ có openai và python-dotenv; còn lại là stdlib. Cần `git` trên PATH.
- Không có test suite, linter hay build. Mọi script chạy từ root dự án bằng `python <script>.py`; xem flag bằng `--help`.
- API key đọc từ `.env` ở root qua `load_dotenv`: `OPENROUTER_API_KEY`, `OPENAI_API_KEY` (bước 6 và 7), `ANTHROPIC_API_KEY` (chỉ bước 7).

## Pipeline (mỗi bước đọc output của bước trước)

| Bước | Script | Input chính → Output |
|---|---|---|
| 1 | `crawl_pypi_versions.py` | PyPI → `data/pypi_versions.json` |
| 2 | `enrich_pypi_versions.py` | → `data/pypi_versions_with_github.json` |
| 3 | `crawl_release_notes.py` | → `data/release_notes.json` + HTML trong `cache/{library}/docs/` |
| 4 | `crawl_source.py` | clone/fetch repo vào `cache/{library}/source` |
| 5 | `build_api_source_tracks.py` | source Git + mapping pairs → `data/{library}/api_source_tracks.json` |
| 6 | `build_migration_evolution.py` (LLM) | tracks + `api_mapping_versions.json` → `data/{library}/migration_evolution.json` |
| 7 | `build_callsite_versions.py` (LLM) | evolution + O/U → `data/{library}/{O,U}_with_versions.json` |
| 8 | `audit_step7.py`, `build_step7_modified.py` | → CSV trong `reports/step7/output/`, rồi `{O,U}_modified.json` (output cuối) |

Bước 1, 2 và 8 không nhận tham số, luôn chạy toàn bộ. Các bước còn lại thu hẹp được; những flag dưới đây không có trong README hoặc dễ bỏ qua:

```powershell
python build_api_source_tracks.py --library seaborn [--mapping-id N] [--from-version X --to-version Y] [--trace-versions]
python build_api_source_tracks.py --library seaborn --enrich-existing   # chỉ bổ sung signatures vào output có sẵn
python build_migration_evolution.py --library numpy --mapping-id 1 --dry-run   # in input gửi model, không gọi API
python build_callsite_versions.py --library numpy --file O --dry-run           # tương tự, không tốn phí
```

`build_callsite_versions.py` báo lỗi nếu output hoặc file tiến độ đã tồn tại; phải thêm `--resume` hoặc `--overwrite` (kể cả sau một lần chạy thử `--max-samples`).

## Kiến trúc cần biết

- **Nguồn version chuẩn** là `data/pypi_versions_with_github_diy.json` (bản chỉnh tay của output bước 2). Bước 3–5 đều đọc file này.
- **Bước 5 đọc source trực tiếp từ object Git** (`git ls-tree`/`git show` theo commit SHA qua `SourceReader` trong `source_evolution_rules.py`), không cần checkout. Nhưng commit và tag của mọi release phải đã được fetch vào `cache/{library}/source`, nếu không release đó bị đánh dấu lỗi khi validate.
- **Phân giải public API** (bước 5): `source_evolution_rules.py` là lõi AST (parse cả cú pháp Python 2 cũ, theo dõi import/alias/wildcard, so sánh cấu trúc source). Package `export_rules/` chứa quy tắc theo thư viện: bước 5 thử quy tắc riêng thư viện và resolver AST chung trước, rồi các fallback (lazy/dynamic export, `tf_export`, rồi binding sinh mã của TensorFlow/SciPy/PyTorch) chỉ khi phân giải tĩnh thất bại. Thứ tự chính xác nằm trong `find_public_api` và `generated_state` của `build_api_source_tracks.py`. Quy tắc export mới đặt trong `export_rules/`.
- **Các script ở root import symbol của nhau** (ví dụ `REPOSITORIES` từ `enrich_pypi_versions.py`, các hằng số và helper của bước 6 được bước 7 dùng lại). Grep `from <module> import` trước khi đổi tên hay xóa symbol.
- **Bước 6 và 7 gọi LLM** với prompt trong `prompts/`. LLM chỉ *chọn/nhóm* các sự kiện và mốc đã tính sẵn từ source; câu trả lời được validate lại với danh sách ứng viên. Mỗi kết quả lưu `input_digest` (gồm prompt, provider, model, input). Khi `--resume`: bước 6 lặng lẽ gọi lại model cho các cặp có digest không khớp; bước 7 từ chối file tiến độ không khớp. Vì vậy sửa prompt nghĩa là chạy lại có trả phí.
- **Bước 7** chạy song song (`--workers`) và ghi tiến độ vào `data/{library}/*.progress.jsonl`. Provider tự chọn theo key có trong môi trường (OpenRouter → OpenAI → Anthropic); cơ chế giãn request khi gặp 429 chỉ bật với OpenAI.
- **Chỉ trạng thái `active`/`deprecated` là gọi được.** Khi `signatures` rỗng (accessor, ufunc), dùng `call_syntax`. Bước 7 và audit bước 8 phải giữ cùng quy tắc này.

## Quy ước dữ liệu và Git

- Chỉ commit các JSON được whitelist trong `.gitignore` (cùng các CSV trong `reports/step7/output/`); không commit `cache/`, `.env`, `*.progress.jsonl`.
- JSON được ghi với `ensure_ascii=False, indent=2`, encoding UTF-8; giữ định dạng này để diff gọn.
