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
│   └── migration_evolution.txt                  # Prompt bước 6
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
│       ├── O_icse.json                          # Mẫu O đã gán version (không đưa vào Git)
│       └── U_icse.json                          # Mẫu U đã gán version (không đưa vào Git)
├── manual_reviews/                              # Bảng tổng hợp để rà soát tay (số mẫu U/O theo mốc của từng cặp)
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

## Bước 6b — Làm sạch đường tiến hóa

**Mô tả:** `clean_migration_evolution.py` hậu xử lý `data/{library}/migration_evolution.json`. Không gọi LLM, chạy lại nhiều lần cho cùng kết quả. Chạy sau bước 6 và sau mỗi lần ghép output bước 6 mới vào file thư viện.

**Quy tắc:**

- Chỉ giữ event ảnh hưởng cách dùng: lifecycle (`active`, `deprecated`, `removed`), thay đổi tham số, `default_changed`.
- Bỏ event implementation, annotation, đường dẫn source, `class_bases_changed`, `error_message_changed` và event bề mặt class (`declared_method_*`, `public_binding_changed`).
- Milestone không còn event nào bị bỏ; `compared_to_version` tính lại theo milestone còn lại.
- `introduced` đổi tên thành `active`. Mọi API có mặt ở milestone đầu, hoặc chuyển từ vắng mặt sang gọi được ở mốc sau, đều có một event `active`.
- Bỏ `default_changed` không đổi hành vi khi không truyền tham số (đã đọc source từng chỗ):
  - Cùng giá trị, khác cách viết: `1`/`1.0`, `0`/`False`, alias trong `DEFAULT_ALIASES` (`Image.BILINEAR`/`PILImageResampling.BILINEAR`, `'coco_detection'`/`AnnotionFormat.COCO_DETECTION`/`AnnotationFormat.COCO_DETECTION`, `CollectiveCommunication.AUTO`/`CommunicationImplementation.AUTO`, `np.mean`/`'mean'`).
  - Default mới là sentinel (`SENTINEL_DEFAULTS`: `np._NoValue`, `_NoValue`, `lib.no_default`, `'deprecated'`, `deprecated`): không truyền thì hành vi như cũ, truyền thì chỉ thêm cảnh báo deprecate. Ví dụ numpy `keepdims` 1.11.2, pandas `downcast` 2.1.0, scipy `even`/`cond`/`rcond`/`legacy` 1.12.0, sklearn `verbose` 1.1.0, seaborn `ci` 0.12.0.
- Bỏ chữ ký stub `@overload` (default `...`) khỏi `api_states`. Nếu chỉ có stub thì lấy chữ ký milestone trước cùng tên tham số và bỏ event chữ ký của API đó ở mốc ấy (pandas `Styler.to_html` 1.5.0, 2.0.0: chữ ký thật không đổi từ 1.4.0 đến 3.0.0).
- Bỏ event tham số (`parameter_added/removed/rename`, `default_changed`) không khớp chữ ký của chính API ở mốc trước/sau: tham số thuộc method của class (`preprocess`, `post_process_*`, `fit`, `__call__`), không thuộc lời gọi constructor mà mẫu dùng. Ví dụ `ViTImageProcessor` 4.32.0 "thêm `input_data_format`" (của `preprocess()`), `GMM` 0.16.0 "thêm `y`" (của `fit()`). Constructor dạng `**kwargs: Unpack[X]` so theo các khóa của TypedDict `X`.
- Wrapper chuyển tiếp nguyên vẹn làm chữ ký đổi giữa dạng che (`*args, **kwargs`) và dạng thật: bỏ event, `api_states` vẫn ghi đúng chữ ký trong source (ví dụ `numpy.product` từ 1.15.0 ghi `(*args, **kwargs)`).
- Wrapper có đổi cách dùng thì giữ event, liệt kê trong `USAGE_CHANGING_FLIPS`: `DataFrame.transpose` 0.18.1 và 1.0.0, `Styler.render` 1.3.0, `torch.chain_matmul` 1.9.0.
- `__init__` đổi sang `**kwargs: Unpack[X]`: nếu mọi tham số cũ là khóa của TypedDict `X` (đọc từ source Git) thì gộp thành một event `positional_to_keyword_only`. Hiện chỉ áp dụng cho 19 lớp ImageProcessor của Transformers ở 5.4.0.

**Chạy:**

```powershell
python clean_migration_evolution.py                       # cả 8 thư viện, ghi đè file tại chỗ
python clean_migration_evolution.py --library tensorflow
python clean_migration_evolution.py --dry-run             # chỉ in thống kê
python clean_migration_evolution.py --output-dir out      # ghi vào out/{library}/migration_evolution.json
```

**Chạy lại bước 6 cho một cặp:**

- Sửa `deprecated_version` trong `data/api_mapping_versions.json` nếu cần.
- Chạy `build_migration_evolution.py --library L --mapping-id N --provider openai --output ...`.
- Thay mapping đó vào file thư viện, chạy lại script này.
- Ánh xạ lại `versions` của O/U nếu mốc của cặp thay đổi.

**`deprecated_version` đã sửa tay** (đối chiếu decorator deprecation trong source):

- 45 `scipy.signal.hanning`: 1.1.0.
- 96, 116: 1.4.0.
- 70, 91: 1.11.0.
- 76, 77: 1.13.1.
- 60, 64, 105: 1.12.0.
- 20 `torch.lu_solve`: 1.13.0. Release notes 1.12.0 ghi deprecate (PR #73806) nhưng commit đó bị revert trước khi phát hành; cảnh báo thật có từ 1.13.0 (PR #77637, `BatchLinearAlgebra.cpp`), cùng lúc `torch.linalg.lu_solve` xuất hiện.
- 97 `tensorflow.metrics.auc` giữ 2.0.0: source không có dấu hiệu deprecation trước khi bị gỡ nên `deprecated` và `removed` cùng một mốc.
- 51 `scipy.stats.itemfreq` và 53 `seaborn.despine`: `deprecated_version` null, không có event `deprecated`.

**Mốc thêm tay** (bước 5 ghi "chưa xác định" nên bước 6 không tạo event; đã đối chiếu source, `source` của event ghi `manual_review`):

- Transformers 5.0.0, 10 cặp `freeze_feature_extractor` (125, 133, 134, 135, 137, 138, 139, 140, 143, 144): API cũ `removed`. Với 137, 138 (`TFHubertForCTC`, `TFWav2Vec2ForCTC`) API mới cũng `removed` vì 5.0.0 xóa toàn bộ `modeling_tf_*.py`.
- SciPy 1.2.0, cặp 46: `scipy.special.errprint` `removed` (commit 9365cef9f, PR #8927).
- SciPy 0.11.0, cặp 51: `scipy.stats.itemfreq` từ `unknown` thành `active` (`def itemfreq(a)` có trong `scipy/stats/stats.py` 0.11.0); bỏ mốc 0.14.0 vì event duy nhất ở đó là `active` này.
- PyTorch, 7 cặp có API cũ chỉ còn stub `raise RuntimeError("... is now removed")` trong `torch/_linalg_utils.py` (bước 5 vẫn coi là có mặt vì tên còn được export): đổi API cũ sang `removed` và thay các event tham số giả (`self` → `input`, `out`, `e`, `v`) bằng một event `removed`. Mốc: 30 `torch.solve` 1.12.0; 17 `torch.eig`, 18 `torch.lstsq`, 21 `torch.matrix_rank` 1.13.0 (cặp 21 thêm mốc mới); 32 `torch.symeig` 2.0.0; 16 `torch.cholesky`, 29 `torch.qr` 2.14.0.
- SciPy 1.14.0, cặp 38: thêm mốc, `scipy.interpolate.interp2d` `removed` (class chỉ còn `__init__` `raise NotImplementedError`, docstring `versionremoved:: 1.14.0`).
- PyTorch, chữ ký thiếu `out=` (bước 5 chép chữ ký từ `native_functions.yaml` nhưng không gộp biến thể out như bộ sinh binding Python `tools/autograd/gen_python_functions.py`): thêm chữ ký Python thật vào `signatures` của `torch.solve` (1.8.0, 1.9.0), `torch.linalg.solve` (1.8.0, 1.9.0, 1.12.0, 1.13.0), `torch.linalg.lstsq` (1.9.0, 1.13.0), `torch.triangular_solve` (1.8.0). 5 mẫu O dùng `out=` được thêm version tương ứng.
- Chạy lại bước 6 cho các cặp này sẽ mất mốc thêm tay; phải thêm lại.

**Kết quả hiện tại:**

- 145 cặp, 573 milestone (trước: 1.559), 1.029 event (trước: 5.489).
- Theo loại: `active` 292, `parameter_added` 201, `deprecated` 143, `parameter_kind_changed` 115, `removed` 111, `parameter_removed` 60, `default_changed` 56, `parameter_order_changed` 22, `positional_to_keyword_only` 19, `parameter_rename` 7, `call_syntax_changed` 3.

**`versions` của O/U:**

- `versions` trong `{O,U}_icse.json` được ánh xạ sang milestone giữ lại gần nhất không sau version cũ, và chỉ khi API đích gọi được ở milestone đó.
- Sau làm sạch không còn version nào ngoài milestone của cặp.
- Script gán version cho mẫu (bước 7, 8 cũ) đã xóa khỏi repo, còn trong lịch sử Git.

**Giới hạn và điểm cần biết:**

- `tensorflow.print`: ở 1.9.0 là alias của `Print(input_, data, …)`, bị gỡ ở 1.10.0–1.11.0, quay lại ở 1.12.0 thành `print_v2(*inputs, **kwargs)`. Chuỗi `active → removed → active` (mapping 60, 64) đúng theo source.
- 523 event lifecycle không có `source_evidence` (291 `active`, 142 `deprecated`, 90 `removed`): `active` và `removed` suy ra từ `api_source_tracks.json`, `deprecated` lấy từ `deprecated_version`.
- `change_severity` chưa tính lại.
- Chưa xác minh baseline của 7 cặp (pytorch 16, 21, 29–32 và tensorflow 78).
- Đổi default hay hành vi mà source không thể hiện không có trong dữ liệu.
