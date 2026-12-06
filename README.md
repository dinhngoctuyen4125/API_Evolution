# API Evolution

## Cấu trúc thư mục

```text
API_Evolution/
├── crawl_pypi_versions.py                       # Bước 1: lấy version từ PyPI
├── enrich_pypi_versions.py                      # Bước 2: ghép Git tag và commit SHA
├── crawl_release_notes.py                       # Bước 3: tải release notes
├── crawl_source.py                              # Bước 4: tải và chuyển version source
├── build_api_source_tracks.py                   # Bước 5: truy source và chữ ký khai báo
├── build_migration_evolution.py                 # Bước 6: tổng hợp đường tiến hóa cặp API
├── clean_migration_evolution.py                 # Bước 6b: làm sạch đường tiến hóa (chỉ giữ event ảnh hưởng cách dùng)
├── build_callsite_versions.py                   # Bước 7: gán mốc version cho mẫu gọi API O/U
├── audit_step7.py                               # Bước 8: rà soát version đã gán
├── build_step7_modified.py                      # Bước 8: tạo bộ mẫu đã sửa
├── source_evolution_rules.py                    # Quy tắc phân giải public API và AST
├── export_rules/                                # Quy tắc export chung và theo thư viện
│   ├── __init__.py
│   ├── python_export_rules.py
│   ├── dynamic_export_rules.py
│   ├── scipy_export_rules.py
│   ├── tensorflow_export_rules.py
│   ├── torch_binding_rules.py
│   └── transformers_export_rules.py
├── prompts/
│   ├── migration_evolution.txt                  # Prompt bước 6
│   └── callsite_version.txt                     # Prompt bước 7
├── data/
│   ├── icsme_data/
│   │   ├── O.json                               # Mẫu gọi API cũ
│   │   └── U.json                               # Mẫu gọi API thay thế
│   ├── api_mapping_pairs.json
│   ├── api_mapping_versions.json
│   ├── pypi_versions.json                       # Kết quả bước 1
│   ├── pypi_versions_with_github.json           # Kết quả bước 2
│   ├── pypi_versions_with_github_diy.json       # Bản chỉnh tay bước 2
│   ├── release_notes.json                       # Kết quả bước 3
│   └── {library}/
│       ├── api_source_tracks.json               # Kết quả bước 5
│       ├── migration_evolution.json             # Kết quả bước 6
│       ├── O_with_versions.json                 # Kết quả bước 7 (tập O)
│       ├── U_with_versions.json                 # Kết quả bước 7 (tập U)
│       ├── O_modified.json                      # Kết quả bước 8 (tập O)
│       ├── U_modified.json                      # Kết quả bước 8 (tập U)
│       └── *.progress.jsonl                     # Tiến độ bước 7 khi chạy
├── manual_reviews/                              # Bảng tổng hợp để rà soát tay (số mẫu U/O theo mốc của từng cặp)
├── reports/step7/                               # Báo cáo rà soát bước 8
├── cache/{library}/                             # Dữ liệu tải về, không đưa vào Git
│   ├── docs/{version}/release_notes.html
│   └── source/                                  # Một Git repository cho mỗi thư viện
├── .gitattributes
├── .gitignore
├── README.md
└── requirements.txt
```

Các file kết quả và file tiến độ chỉ xuất hiện sau khi chạy bước tương ứng; `{library}` là tên thư viện, ví dụ `numpy`.

## Chuẩn bị môi trường

```powershell
conda create -n api_crawl python=3.10 -y
conda activate api_crawl
pip install -r requirements.txt
git --version
```

Bước 4 cần chương trình Git (`git.exe`), nên sau khi kích hoạt môi trường, PowerShell phải chạy được lệnh `git --version`.

## Bước 1 — Lấy version từ PyPI

**Mô tả:** đọc lịch sử phát hành của 8 thư viện trên PyPI. Script lấy các tên version chỉ gồm số và dấu chấm, như `X.Y`, `X.Y.Z`, rồi sắp xếp tăng dần theo từng thư viện.

**Chạy toàn bộ:**

```powershell
python crawl_pypi_versions.py
```

**Output:** `data/pypi_versions.json`, mỗi bản ghi có `library` và `version`.

## Bước 2 — Ghép Git tag và commit SHA

**Mô tả:** đọc output bước 1, tìm Git tag tương ứng trong repository của từng thư viện và lấy commit SHA. Script cũng xét tag khác cách viết nhưng tương đương về số version, chẳng hạn `0.3` và `v0.3.0`.

**Chạy toàn bộ:**

```powershell
python enrich_pypi_versions.py
```

**Output:** `data/pypi_versions_with_github.json`, giữ `library`, `version` và thêm `tag`, `commit_sha`, `source_url`. `source_url` trỏ tới cây mã nguồn theo commit SHA.

**Ngoại lệ / xử lý tay:**

- Loại `pandas` `0.1` và `0.2` vì không có tag tương ứng trong repository hiện tại
- Loại `transformers` `0.1` vì là package trùng tên, không thuộc Hugging Face
- Loại `transformers` `4.25.0` vì không tìm thấy tag và source code tương ứng trên GitHub.
- Với `transformers` `5.10.4`, PyPI ghi `5.10.4` nhưng [GitHub dùng tag `v5.10.3`](https://github.com/huggingface/transformers/releases/tag/v5.10.3), nên bản chỉnh tay dùng tag, SHA và URL mã nguồn của `v5.10.3`.

## Bước 3 — Lấy release notes

**Mô tả:** đọc bản chỉnh tay ở bước 2, tìm trang tài liệu hoặc trang GitHub theo từng version và lưu toàn bộ HTML vào `cache/`.

**Chạy toàn bộ:**

```powershell
python crawl_release_notes.py
```

**Chạy riêng:**

```powershell
# Một thư viện hoặc một version.
python crawl_release_notes.py --library transformers
python crawl_release_notes.py --library numpy --version 1.25.0

# Tải lại HTML của những bản được chọn.
python crawl_release_notes.py --library transformers --refresh

# Chạy 7 thư viện ngoài NumPy.
python crawl_release_notes.py --library pandas --library pytorch --library scipy --library scikit-learn --library seaborn --library tensorflow --library transformers
```

**Output:** `data/release_notes.json` giữ các trường đầu vào và thêm:

- `release_url` là URL trên web
- `release_path` là đường dẫn tương đối tới HTML trên máy.

## Bước 4 — Tải source code

**Mô tả:** mỗi thư viện tải source code tại Github, lưu tại `cache/{library}/source`; lần đầu lấy commit của nhánh mặc định. Dùng `--version` để chuyển sang commit SHA của version trong `data/pypi_versions_with_github_diy.json`.

**Chạy toàn bộ:**

```powershell
python crawl_source.py --all
```

**Chạy riêng:**

```powershell
# Một thư viện.
python crawl_source.py --library numpy

# Chuyển source sang commit của một version.
python crawl_source.py --library numpy --version 1.4.1
```

**Output:** `cache/{library}/source`, một Git repository cho mỗi thư viện.

## Bước 5 — Dựng đường tiến hóa source cho từng API

**Mô tả:** đọc các cặp trong `data/api_mapping_pairs.json`, truy source ở từng commit của `data/pypi_versions_with_github_diy.json` và ghi đường tiến hóa riêng cho deprecated API và replacement API.

**Chiến lược tìm kiếm:**

- Xác thực commit/tag của release; dùng lại kết quả nếu danh sách đường dẫn và các file liên quan không đổi.
- Thử quy tắc export riêng của Transformers, rồi phân giải định nghĩa, import, alias, wildcard import và thành viên class bằng AST.
- Nếu tìm thấy API, xác định public binding. Nếu chưa, thử dynamic/lazy export rồi decorator export của TensorFlow.
- Nếu vẫn chưa xác nhận được, kiểm tra ufunc sinh mã của SciPy hoặc Python binding của PyTorch.
- Lấy chữ ký `def` đã khai báo; với alias hoặc hàm sao chép, lần theo hàm nguồn. Wrapper giữ chữ ký `def` của chính nó.
- Với accessor `DataFrame.loc` và ufunc `special.betainc`, ghi cú pháp được source xác nhận vào `call_syntax`; `signatures` chứa các chữ ký xác định được, hoặc `[]` nếu không có.
- Ngoại lệ tên TensorFlow: `tensorflow.mixed_precision.DynamicLossScale` và `FixedLossScale` từ TF 2.4 chỉ còn trong danh sách `v1=[...]` của `@tf_export`, nên tên v2 luôn vắng. `_QUERY_ALIASES` trong `export_rules/tensorflow_export_rules.py` tra source như `tensorflow.compat.v1.mixed_precision.*` nhưng output giữ tên gốc.

**Chạy riêng:**

```powershell
python build_api_source_tracks.py --library seaborn
```

**Output:** `data/{library}/api_source_tracks.json`.

**Schema output:**

```text
[]
└── mapping_id, library
    └── api_states[]                        # lịch sử API cũ và API thay thế
        ├── role, api
        ├── versions[]                      # các release xác nhận có API
        │   ├── version, commit_sha
        │   ├── source_location             # path, line_start, line_end
        │   ├── public_binding              # kind, path, target
        │   ├── signatures[], return_annotation
        │   ├── call_syntax                # cú pháp accessor/ufunc (nếu có)
        │   └── evidence_refs[]
        ├── transitions[]                   # so sánh hai release liền kề
        │   ├── from_version, to_version, status, evidence_refs[]
        │   └── changes[]                   # kind, scope, parameter/method, before, after, evidence_refs[]
        ├── coverage                        # version/khoảng có, vắng, chưa rõ
        └── evidence[]                      # source, binding, Git diff, so sánh AST theo ID
```

## Bước 6 — Tổng hợp đường tiến hóa của cặp migration

**Mô tả:** đọc `data/{library}/api_source_tracks.json` và `deprecated_version` trong `data/api_mapping_versions.json`. Script tạo sự kiện deprecated khi có version; với `deprecated_version: null`, không tạo sự kiện này. LLM chọn và nhóm các sự kiện đã có thành đường tiến hóa của cặp API.

**Chọn API gọi model:**

```powershell
$env:OPENAI_API_KEY = "sk-..."
$provider = "openai"
```

**Chạy từng thư viện:**

```powershell
python build_migration_evolution.py --library numpy --mapping-id 1 --provider $provider --dry-run
python build_migration_evolution.py --library numpy --provider $provider
python build_migration_evolution.py --library numpy --provider $provider --resume
```

**Output:** `data/{library}/migration_evolution.json`. Khi chọn `--mapping-id`, script ghi `migration_evolution_mapping_{id}.json` để không ghi đè output toàn thư viện.

**Schema dự kiến:**

```text
[]                                           # Một phần tử cho mỗi cặp migration
└── mapping_id, library                      # ID cặp, tên thư viện
    ├── seed                                 # deprecated_api, replacement_api
    ├── deprecated_version: string|null      # Version có thông báo deprecated từ bước trước, nếu có
    ├── milestones[]                         # Các mốc hợp nhất theo thứ tự version
    │   ├── version: string
    │   ├── compared_to_version: string|null # Mốc trước đó; null ở mốc đầu tiên
    │   ├── api_states[]                     # Trạng thái của cả hai API tại mốc này
    │   │   ├── name, status
    │   │   ├── signatures: string[]
    │   │   └── call_syntax: object|null
    │   └── changes[]                        # Các thay đổi được chọn cho mốc này
    │       ├── api, type, parameter
    │       ├── old_value, new_value, from_version
    │       └── source, replace_to, source_evidence[]
    └── model, input_digest                   # Model đã dùng, mã băm của input
```

- `status`: `active`, `deprecated`, `removed`, `absent` hoặc `unknown`.
- Với API được xác nhận có mặt tại mốc, `signatures` chứa các chữ ký gọi được; `call_syntax` chứa cú pháp accessor hoặc ufunc nếu có.
- Với API vắng mặt hoặc chưa xác định tại mốc, `signatures` là `[]` và `call_syntax` là `null`.
- `changes[]` ghi sự kiện deprecated, thay đổi source hoặc trạng thái API; `source_evidence[]` giữ bằng chứng từ bước 5 nếu có.
- `from_version` là version gốc của thay đổi, có thể khác `compared_to_version` của mốc.

**Ngoại lệ đã xử lý tay (`deprecated_version` trong `data/api_mapping_versions.json`):** đã đối chiếu với decorator deprecation trong source TensorFlow và SciPy; sửa xong phải chạy lại bước 6 cho đúng các cặp đó (`--mapping-id`), rồi ghép vào file thư viện và chạy bước 6b.

| id | API | Cũ | Mới | Căn cứ |
| --- | --- | --- | --- | --- |
| 45 | `scipy.signal.hanning` | 1.9.0 | 1.1.0 | xác định tay; 1.9.0 là mốc `removed` |
| 116 | `tensorflow.uniform_unit_scaling_initializer` | 2.0.0 | 1.4.0 | marker deprecation trong source từ 1.4.0 |
| 96 | `tensorflow.initializers.uniform_unit_scaling` | 2.0.0 | 1.4.0 | `@deprecated` trên `UniformUnitScaling` từ 1.4.0, bản đầu có API |
| 91, 70 | `tensorflow.compat.v1.uniform_unit_scaling_initializer`, `...initializers.uniform_unit_scaling` | 2.0.0 | 1.11.0 | API có mặt từ 1.11.0, `@deprecated` ngay từ bản đó |
| 76, 77 | `tensorflow.compat.v1.multinomial`, `...random.multinomial` | 2.0.0 | 1.13.1 | xác định tay từ source khi rà soát |
| 60 | `tensorflow.Print` | 2.0.0 | 1.12.0 | `@deprecated("2018-08-20", "Use tf.print …")` xuất hiện ở 1.12.0 |
| 64 | `tensorflow.compat.v1.Print` | 2.0.0 | 1.12.0 | cùng hàm `Print` và cùng decorator với id 60, xuất hiện ở 1.12.0 |
| 105 | `tensorflow.sparse_to_dense` | 2.0.0 | 1.12.0 | `@deprecation.deprecated` xuất hiện ở 1.12.0 |

- `tensorflow.metrics.auc` (id 97) giữ `deprecated_version: 2.0.0`: source không có dấu hiệu deprecation trước khi API bị gỡ ở 2.0.0, nên hai event `deprecated` và `removed` nằm cùng một mốc.
- `scipy.stats.itemfreq` (51) và `seaborn.despine` (53) có `deprecated_version: null`, không có event `deprecated`.
- `tensorflow.print` có mặt ở 1.9.0 chỉ như alias của hàm `Print(input_, data, …)` cũ, mất ở 1.10.0–1.11.0 và xuất hiện lại ở 1.12.0 với hàm `print_v2(*inputs, **kwargs)`. Dữ liệu ghi đúng theo source; nhãn `versions` của mẫu O/U chỉ kiểm khớp chữ ký nên vẫn có thể gắn 1.9.0 cho cách gọi kiểu mới.

## Bước 6b — Làm sạch đường tiến hóa

**Mô tả:** `clean_migration_evolution.py` hậu xử lý `data/{library}/migration_evolution.json`, không gọi LLM và chạy lại nhiều lần cho cùng kết quả. Chạy sau bước 6, và chạy lại mỗi khi ghép output bước 6 mới vào file thư viện.

**Quy tắc:**

- Chỉ giữ event ảnh hưởng cách dùng API: lifecycle (`active`, `deprecated`, `removed`), thay đổi tham số và `default_changed`. Bỏ implementation, annotation, đường dẫn source, `class_bases_changed`, `error_message_changed` và các event bề mặt class (`declared_method_*`, `declared_methods_changed`, `public_binding_changed`). Milestone không còn event nào bị bỏ; `compared_to_version` tính lại theo milestone còn lại.
- `introduced` đổi tên thành `active`. Mọi API có mặt ở milestone đầu tiên đều có một event `active`; API chuyển từ vắng mặt sang gọi được ở mốc sau cũng có `active`.
- Bỏ event "signature collapse": chữ ký đổi giữa dạng che (chỉ có `*args/**kwargs`) và dạng thật do hàm là wrapper chuyển tiếp nguyên vẹn. Ở các mốc đó, chữ ký che được thay bằng chữ ký thật gần nhất khi API có mặt liên tục. Wrapper có đổi cách dùng được giữ nguyên, liệt kê trong `USAGE_CHANGING_FLIPS` (`DataFrame.transpose` 0.18.1 và 1.0.0, `Styler.render` 1.3.0, `torch.chain_matmul` 1.9.0); mỗi mục đã đọc code wrapper để xác nhận.
- `__init__` đổi sang `**kwargs: Unpack[X]`: nếu mọi tham số cũ đều là khóa của TypedDict `X` (đọc từ source Git của version đó) thì các event `parameter_removed`/`parameter_added`/… của API ở mốc đó được gộp thành một event `positional_to_keyword_only` (`old_value` là danh sách tham số cũ, `new_value` là `**kwargs: Unpack[X]`). Hiện chỉ áp dụng cho 19 lớp ImageProcessor của Transformers ở 5.4.0. Giá trị mặc định chuyển sang thuộc tính lớp không được ghi nhận.

**Chạy:**

```powershell
python clean_migration_evolution.py                       # cả 8 thư viện, ghi đè file tại chỗ
python clean_migration_evolution.py --library tensorflow
python clean_migration_evolution.py --dry-run             # chỉ in thống kê
python clean_migration_evolution.py --output-dir out      # ghi vào out/{library}/migration_evolution.json
```

Chạy lại bước 6 cho một cặp: `build_migration_evolution.py --mapping-id N --output ...`, thay mapping đó vào file thư viện, chạy lại script này, rồi ánh xạ lại `versions` của O/U nếu mốc của cặp thay đổi.

**Kết quả hiện tại:** 145 cặp, 644 milestone (trước khi làm sạch: 1.559) và 1.189 event (trước: 5.489). Theo loại: `active` 292, `parameter_added` 278, `deprecated` 143, `default_changed` 121, `parameter_kind_changed` 115, `parameter_removed` 96, `removed` 90, `parameter_order_changed` 22, `positional_to_keyword_only` 19, `parameter_rename` 10, `call_syntax_changed` 3.

**Ánh xạ `versions` của O/U:** các `versions` trong `{O,U}_with_versions.json` ban đầu chọn trên milestone cũ. Mỗi version cũ được đổi sang milestone giữ lại gần nhất không sau nó, và chỉ khi API đích gọi được ở milestone đó. Sau làm sạch không còn version nào ngoài milestone của cặp; 66 mẫu rỗng ngay từ đầu vì không có milestone tương thích (xem `reports/step7/README.md`).

**Giới hạn đã biết:** 525 event lifecycle không có `source_evidence`; `change_severity` chưa tính lại; chưa xác minh baseline của 7 cặp (pytorch 16, 21, 29–32 và tensorflow 78); đổi default hay hành vi mà source không thể hiện không có trong dữ liệu.

## Bước 7 — Gán các mốc version khả dĩ cho lời gọi API

**Mô tả:** đọc `data/{library}/migration_evolution.json`. Với từng mẫu trong `O.json` và `U.json`, trích `api_call` rồi dùng LLM chọn các mốc có trạng thái phù hợp. Model so lời gọi với từng chữ ký trong `signatures`; khi danh sách rỗng, model dùng `call_syntax` của indexer hoặc ufunc.

**Chạy từng thư viện:**

```powershell
python build_callsite_versions.py --library numpy --file O --dry-run
python build_callsite_versions.py --library numpy --file O
python build_callsite_versions.py --library numpy --file U

# Hoặc chạy thử 10 mẫu O rồi tiếp tục
python build_callsite_versions.py --library numpy --file O --max-samples 10
python build_callsite_versions.py --library numpy --file O --resume

# Mặc định tối đa 8 workers
python build_callsite_versions.py --library numpy --file O --provider openai --workers 4 --resume
```

**Output:** `data/{library}/O_with_versions.json` hoặc `U_with_versions.json`.

- Mỗi mẫu giữ nguyên các trường đầu vào, thêm `api_call` (lời gọi API) ngay trước `versions[]`. Model dùng `api_call` thay cho `reference` để chọn các **mốc của timeline** phù hợp.
- `--max-samples` tạo output một phần; `--resume` dùng file tiến độ cùng phiên bản prompt để xử lý các mẫu còn lại.

## Bước 8 — Rà soát và sửa version

**Mô tả:**

- `audit_step7.py` kiểm tra tĩnh kết quả bước 7 bằng `signatures`/`call_syntax` trong `migration_evolution.json`; ghi ba CSV để rà soát (xem [hướng dẫn](reports/step7/README.md)).
- `build_step7_modified.py` dùng `invalid_selected_versions.csv`, `possible_omitted_versions.csv` và các dòng `possible_false_negative` trong `empty_samples_audit.csv` để xóa/thêm `versions`.

**Chạy:**

```powershell
python audit_step7.py
python build_step7_modified.py
```

**Output:** các CSV trong `reports/step7/output/` và `data/{library}/O_modified.json`, `U_modified.json`.
