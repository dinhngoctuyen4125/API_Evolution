# BÁO CÁO TÓM TẮT KẾT QUẢ KIỂM TOÁN DATASET API EVOLUTION

**Dành cho:** Nhóm xây dựng và xử lý dataset  
**Nguồn:** Báo cáo *Dataset Audit — API Evolution cho Continual Adaptation của Code LLM*, ngày 06/12/2026, trả lời Q1–Q49 và các phụ lục.  
**Mục đích:** Tổng hợp những kết quả quan trọng, giải thích ý nghĩa của chúng và chỉ ra các vấn đề cần nhóm data kiểm tra/xử lý tiếp.  
**Phạm vi xác minh:** Các con số trong tài liệu này **được trích từ báo cáo audit do agent chạy script**, chưa được người viết chạy lại toàn bộ pipeline và đối chiếu với repository gốc. Những đề xuất xử lý được đánh dấu rõ; không coi suy luận là nhãn đã kiểm chứng.

---

## 1. Tóm tắt cho người chưa đọc báo cáo gốc

Bộ dataset có **quy mô lớn và phần lịch sử API tương đối phong phú**, gồm 145 cặp API cũ → API thay thế, 1.559 mốc tiến hóa, 5.489 sự kiện thay đổi và 51.937 mẫu code trên tám thư viện Python. Điểm mạnh nhất là **có trạng thái và chữ ký API theo nhiều phiên bản**, thay vì chỉ biết một cặp API cũ–mới.

Tuy nhiên, **dataset hiện tại chưa thể sử dụng nguyên trạng như một benchmark hoàn chỉnh cho continual adaptation/code generation**. Nguyên nhân chính:

1. **Không phải tất cả 5.489 change events đều thay đổi cách sử dụng API.** Theo quy tắc phân loại do agent audit đề xuất, chỉ 2.330 (42,4%) sự kiện có khả năng ảnh hưởng usage; 3.159 (57,6%) còn lại chủ yếu thuộc nhóm annotation, implementation hoặc thay đổi nội bộ. Đây là phân loại sơ bộ, không phải ground truth đã xác minh.
2. **Nhiều change events có dấu hiệu nhiễu hoặc giả.** Agent phát hiện 772 sự kiện liên quan hiện tượng signature bị che thành `*args/**kwargs`, 498 sự kiện lặp giữa các mapping, 12 sự kiện `error_message_changed` thực chất là thay đổi vị trí dòng, cùng nhiều annotation/default thay đổi chỉ về cách viết.
3. **Nhãn `versions` của mẫu code không phải phiên bản thực tế của project.** Nó phần lớn phản ánh các milestone mà API tồn tại, không bảo đảm mẫu code chạy đúng trên tất cả các phiên bản được ghi.
4. **Nhãn `outdated` không đồng nghĩa với “code sai”.** Phần lớn cặp API có giai đoạn API cũ và API mới cùng tồn tại; API deprecated có thể vẫn được gọi hợp lệ. Vì vậy, một `expected call` luôn trỏ tới replacement không đủ để chấm đúng/sai theo version.
5. **Code samples chưa gắn với từng lần thay đổi API.** Dữ liệu có các mẫu dùng API cũ/mới, nhưng chưa có tập ví dụ được xác minh tại mỗi transition, cũng chưa có test và môi trường chạy.
6. **Code context bị giới hạn ở mảnh của một hàm.** Phần lớn mẫu không có cấu hình dependencies, repository/commit, version Python hoặc thông tin class/import đầy đủ. Không thể mặc định suy ra được version project từ code context.
7. **Phân bố dữ liệu rất lệch.** Một vài thư viện và mapping chiếm phần lớn events/samples; cần kiểm soát khi lấy mẫu, chia tập và báo cáo kết quả.

**Kết luận ngắn:** Dataset **đủ giá trị để phát triển một benchmark nghiên cứu lịch sử/tiến hóa API**, nhưng trước khi dùng cho học liên tục và đánh giá code cần ít nhất: **làm sạch transitions → xác định tính hợp lệ theo version → gắn code samples vào transitions → xây split và kiểm thử**.

*Nguồn trong audit: mục 0, Q6, Q12–Q19, Q20–Q31, Q47–Q48, J1–J2.*

---

## 2. Quy mô và phân bố dữ liệu

### 2.1. Các đơn vị cần hiểu rõ

- **Mapping:** Một cặp API được coi là quan hệ deprecated → replacement, ví dụ `pandas.DataFrame.applymap → pandas.DataFrame.map`.
- **Milestone:** Một mốc version có ghi nhận trạng thái API và/hoặc thay đổi của mapping. **Không đồng nghĩa** một bản phát hành liên tiếp của thư viện.
- **Change event:** Một sự kiện chi tiết ở một milestone, chẳng hạn thêm tham số, thay đổi default, deprecate hoặc đổi public binding. Một milestone có thể có nhiều events.
- **O_expand:** Mẫu code đang gọi API phía cũ (`outdated` theo nhãn dataset).
- **U_expand:** Mẫu code đang gọi API replacement (`up-to-dated` theo nhãn dataset).

### 2.2. Thống kê tổng

| Chỉ số | Kết quả audit |
|---|---:|
| Thư viện Python | **8** |
| API mappings | **145** |
| Milestones | **1.559** |
| API states | **3.118** |
| Change events | **5.489** |
| Loại change events | **25** |
| O samples | **27.982** |
| U samples | **23.955** |
| Tổng code samples | **51.937** |
| Số file JSON | **32** (mỗi thư viện 4 file) |

### 2.3. Phân bố theo thư viện

| Thư viện | Mappings | Milestones | Events | Events có khả năng ảnh hưởng usage* | O samples | U samples |
|---|---:|---:|---:|---:|---:|---:|
| NumPy | 3 | 24 | 70 | 40 | 3.127 | 3.036 |
| pandas | 10 | 138 | 333 | 104 | 362 | 735 |
| PyTorch | 21 | 170 | 312 | 88 | 8.089 | 8.991 |
| scikit-learn | 4 | 74 | 282 | 99 | 1.551 | 1.652 |
| SciPy | 18 | 155 | 309 | 112 | 1.828 | 1.970 |
| seaborn | 3 | 34 | 185 | 143 | 2.123 | 1.547 |
| TensorFlow | 57 | 521 | 837 | 455 | 10.285 | 5.256 |
| Transformers | 29 | 443 | 3.161 | 1.289 | 617 | 768 |
| **Tổng** | **145** | **1.559** | **5.489** | **2.330** | **27.982** | **23.955** |

\* *“Usage-affecting” là nhóm do agent đề xuất theo loại sự kiện, gồm cả lifecycle; cần kiểm tra và làm sạch ở mức từng transition trước khi coi là nhãn chính thức.*

**Nhận xét quan trọng:**

- Transformers chiếm **57,6% change events** nhưng chỉ **2,7% mẫu code**. Đây là tập giàu lịch sử nhưng tương đối ít ví dụ usage.
- TensorFlow có **57/145 mappings (39,3%)**.
- PyTorch và TensorFlow cộng lại chiếm **62,8% số code samples**.
- Phân bố số mẫu theo mapping rất lệch: hệ số Gini audit báo cáo **0,75**; **top 10 mappings chiếm 50,9%** số mẫu gán được.

**Ý nghĩa cho nhóm data:** Không thể so sánh các thư viện bằng số events hoặc số samples thô. Cần thống kê theo *mapping*, *API family*, *transition* và loại thay đổi, đồng thời tránh để một thư viện/một họ API quyết định toàn bộ kết quả.

*Nguồn: Q4–Q5.*

---

## 3. Cấu trúc bốn file và vấn đề nối dữ liệu

Mỗi thư viện có bốn file:

| File | Nội dung chính | Điểm cần lưu ý |
|---|---|---|
| `migration_evolution.json` | 145 mapping với `milestones`, `api_states`, `changes`, `source_evidence` | Chứa lõi lịch sử tiến hóa |
| `migration_evolution_modified.json` | Bản trên cộng trường `change_severity` | Audit cho biết 145/145 mapping giống nhau khi bỏ trường severity |
| `O_expand.json` | Mẫu code dùng API cũ | Không có `mapping_id` gắn sẵn |
| `U_expand.json` | Mẫu code dùng replacement API | Có thể liên quan nhiều mapping cùng replacement |

**Vấn đề nối dữ liệu:**

- Agent nối O/U với lịch sử API bằng cặp tên `(deprecated_api, replacement_api)`.
- **100% mẫu O/U nối được tới ít nhất một mapping**, nhưng **6.854 U samples (28,6%) không xác định duy nhất một mapping** vì nhiều API cũ có chung replacement, đặc biệt ở TensorFlow.
- Ví dụ: nhiều API cũ có thể cùng dẫn tới `tf.cast`. Một mẫu code chứa `tf.cast` không chứng minh nó được migrate từ API cũ nào.
- Một số mapping TensorFlow bị chồng chéo đường gọi `tf.X` và `tf.compat.v1.X`; audit phát hiện **1.867 mẫu O** có nguy cơ gán compat sai/ngữ nghĩa không rõ.

**Cần nhóm data làm rõ:** Quy tắc tạo `mapping_id`, cách quy thuộc U sample, liệu có thể lưu **danh sách mapping ứng viên + mức tin cậy** thay vì gán một nhãn duy nhất hay không.

*Nguồn: Q1–Q3, Q18.*

---

## 4. Dataset có đủ lịch sử tiến hóa cho bài toán continual không?

### 4.1. Có nhiều mốc, nhưng không phải mốc nào cũng có thay đổi đáng học

- Tổng số **1.559 milestones** là mốc phát hiện thay đổi/trạng thái, không phải danh sách liên tục mọi bản release.
- Một milestone có thể xuất hiện vì annotation/implementation đổi, trong khi cách gọi API không thay đổi.
- Agent đếm được **742 mốc (mapping, milestone)** có ít nhất một event có khả năng ảnh hưởng usage (định nghĩa rộng, bao gồm lifecycle).
- Nếu bỏ lifecycle, còn **521 mốc**. Nếu chỉ xét thay đổi **signature + default** (định nghĩa chặt), còn **315 mốc**.

### 4.2. Số mapping có chuỗi nhiều lần thay đổi

| Ngưỡng số mốc usage-affecting / mapping | Định nghĩa rộng, bỏ lifecycle | Chỉ signature + default |
|---|---:|---:|
| Ít nhất 2 mốc | 102 | 59 |
| **Ít nhất 3 mốc** | **77** | **42** |
| Ít nhất 4 mốc | 58 | 32 |
| Ít nhất 5 mốc | 48 | 31 |

**Lưu ý:** 19 mappings Transformers thuộc cùng một họ ImageProcessor, nên số chuỗi độc lập về nội dung thực tế ít hơn số mapping. Nếu loại họ này, nhóm **≥3 mốc chặt chỉ còn khoảng 23 mappings** theo audit.

**Ý nghĩa:** Hướng học nhiều đợt là khả thi **ở mức trạng thái/chữ ký API** trên một phần dữ liệu, nhưng không nên nói 145 mappings đều có “lịch sử dài đủ cho continual”. Cần đánh dấu rõ subset đủ chất lượng, số đợt hợp lệ, và số mẫu code liên quan cho từng đợt.

### 4.3. Version chronology chưa đủ rõ

- Mỗi mapping có chuỗi milestone riêng; không có một timeline release đầy đủ và thống nhất cho toàn thư viện.
- **76,7% events** có `from_version` khác `compared_to_version`.
- Theo audit, `from_version` gần với tag đứng trước thay đổi trong git diff, còn `compared_to_version` là milestone trước đó của mapping.

**Rủi ro:** Nếu dùng `compared_to_version → milestone` làm một thay đổi tức thời, có thể phóng đại khoảng cách giữa các lần cập nhật. Cần thống nhất dùng trường nào cho *transition trước–sau* và xác minh timeline trên một số case.

*Nguồn: Q6–Q11, Q30.*

---

## 5. Phân loại Major / Moderate / Low: phát hiện lớn nhất về chất lượng nhãn

### 5.1. Phân bố severity hiện tại

| Severity | Events | Tỷ lệ |
|---|---:|---:|
| Major | 961 | 17,5% |
| Moderate | 2.042 | 37,2% |
| Low | 2.486 | 45,3% |
| **Tổng** | **5.489** | **100%** |

**Vấn đề không nằm ở số lượng mà ở ý nghĩa nhãn.** Agent tìm thấy severity có thể tái lập gần như toàn bộ bằng luật dựa trên `change_type` và nội dung `old_value/new_value`. Điều này **gợi ý nhãn là phân loại biến đổi cú pháp**, không phải mức độ breaking change và càng không phải độ khó đối với Code LLM. Do gói dữ liệu không có script sinh nhãn, cơ chế gán nhãn cần được nhóm data xác nhận.

Ví dụ:

- `deprecated` luôn ở mức **Major**, dù API thường vẫn gọi được.
- `declared_method_added/removed` có thể là phương thức private nhưng vẫn được ghi Major.
- `parameter_added` thường là Moderate, nhưng nếu thêm tham số tùy chọn thì lời gọi cũ vẫn hợp lệ.
- `default_changed` khi **thay giá trị mặc định thật** lại được xếp Low, dù có trường hợp code vẫn chạy nhưng đầu ra khác.

### 5.2. Phân loại theo tác động thực tế nên tách khỏi severity

Theo đề xuất của agent:

| Nhóm cần phân biệt | Ví dụ | Ý nghĩa đối với code |
|---|---|---|
| Lifecycle | introduced, deprecated, removed | API xuất hiện, còn tồn tại nhưng được cảnh báo, hoặc không còn khả dụng |
| Signature / cách gọi | thêm/xóa/đổi tên tham số, keyword-only, đổi thứ tự | Có thể làm lời gọi cũ lỗi hoặc đổi cách truyền tham số |
| Public binding / export | đổi đường import hoặc tên public | Có thể ảnh hưởng `tf.X` so với `tf.compat.v1.X` |
| Default / behavior | default value thay đổi | Có thể chạy không lỗi nhưng tạo kết quả khác |
| Nội bộ / không xác định tác động | annotation, implementation, vị trí source | Chưa thể suy ra người dùng phải đổi cách gọi |

**Khuyến nghị gửi nhóm data:** Giữ `change_severity` như một trường lịch sử nếu cần, nhưng **bổ sung `usage_impact_type`, `is_breaking`, `confidence`, `validation_status`**. Không tự suy `is_breaking=True` từ Major.

*Nguồn: Q12–Q17.*

---

## 6. Các lỗi, nhiễu và mâu thuẫn agent phát hiện

| Vấn đề | Thống kê trong audit | Vì sao phải xử lý |
|---|---:|---|
| `signature collapse`: wrapper lộ `*args/**kwargs` | **772 events / 53 transitions / 33 mappings** | Có thể tạo ra hàng loạt `parameter_removed` và `parameter_added` giả |
| Event trùng giữa mappings | **498 events dư**; 5.489 tổng, 4.991 tổ hợp sự kiện duy nhất theo khóa audit | Có thể làm phồng thống kê loại thay đổi |
| `error_message_changed` thực ra thay đổi line location | **12 events** | Nhãn loại sự kiện sai |
| Annotation chỉ khác cách viết | **364 / 1.129** annotation events | Không nhất thiết đổi usage |
| `default_changed` mang tính cosmetic | **7 events** | `1 → 1.0` thường không phải đổi hành vi |
| Nghi vấn rename kwarg bị tách thành remove + add | **Ít nhất 17 cặp** | Làm sai loại transition và số lần thay đổi |
| `api_states` active nhưng thiếu signature | **42 states** | Không thể kiểm tra chữ ký đầy đủ |
| Mâu thuẫn `deprecated_version` và `api_states` | **7 mappings** | Không biết lấy nguồn nào làm mốc chuẩn |

**Ví dụ rất dễ hiểu — NumPy `alltrue → all`:** Ở một mốc, wrapper có thể khiến chữ ký trông như mất nhiều tham số rồi được thay bằng `*args, **kwargs`. Agent phát hiện đó có thể là **artifact của cách trích xuất chữ ký**, chứ không chứng minh API thực sự bỏ hàng loạt tham số. Nếu giữ nguyên, mình sẽ đánh giá sai độ phức tạp của evolution.

**Một điểm số liệu audit cần kiểm tra lại:** Báo cáo ghi **4.903 events có `git_diff`** và **410 events không có `source_evidence`**, trong tổng 5.489 events. Như vậy còn **176 events** chưa được giải thích rõ thuộc nhóm evidence nào. Phần tóm tắt audit có câu dễ hiểu là “trừ 410 event đều có git diff”, nhưng số đếm không khớp. Nhóm data nên xuất thống kê ba nhóm: *có git_diff / có evidence khác nhưng không có git_diff / hoàn toàn không có evidence*, kèm ví dụ từng nhóm.

Đồng thời, **410 sự kiện lifecycle** (`introduced`, `deprecated`, `removed`) có `source_evidence=[]` trong gói; audit nói chúng tham chiếu những file nguồn ngoài không được đính kèm. Đây là nhóm cần kiểm chứng kỹ vì quyết định API có khả dụng ở version nào.

**Ưu tiên:** Vệ sinh các lỗi có thể làm sai nhãn transition trước; chưa cần xóa tất cả event nội bộ khỏi dữ liệu gốc. Có thể lưu `raw_events` và tạo `clean_usage_events` riêng.

*Nguồn: Q18–Q19, mục 0.*

---

## 7. Vấn đề lớn với nhãn version và “API cũ/sai”

### 7.1. `versions` KHÔNG phải version thực tế của project

Agent thấy mọi phần tử trong `versions` đều nằm trong các milestone của mapping liên quan. Phần lớn nhãn giống tập version mà API mục tiêu tồn tại (`active` hoặc `deprecated`); không có thông tin repo, commit, file dependency hoặc Python environment để xác nhận version thực tế nơi code chạy.

Các kết quả đáng chú ý:

- **51.937/51.937** samples không xác định được version project thật từ metadata hiện tại.
- **67 samples** có `versions=[]`.
- **49.003 samples** có từ hai version trở lên — đây không phải nhiều môi trường đã được test.
- **409 samples** có dấu hiệu xung đột kwarg/số đối số với **ít nhất một version được gán** qua kiểm tra tĩnh: **392 O của scikit-learn và 17 U của seaborn**. Đây là **cận dưới**, chưa bao gồm lỗi hành vi.
- **25.835/49.003 (52,7%)** mẫu có nhiều version mà cửa sổ version đi qua ít nhất một thay đổi signature/default của API mục tiêu; không thể mặc định cùng một code vẫn đúng với mọi mốc.

**Ví dụ — `sklearn.mixture.GMM`:** Một sample dùng tham số `covariance_type`, nhưng bị gắn cả những version cũ khi tham số tương ứng còn có tên `cvtype`. Khi chạy ở version cũ đó, code có nguy cơ báo lỗi do tham số không được hỗ trợ.

**Việc cần làm:** Phân biệt rõ:

1. `possible_versions_from_presence`: API được ghi nhận tồn tại ở những version nào;
2. `signature_compatible_versions`: lời gọi cụ thể được signature ở version nào chấp nhận;
3. `execution_verified_versions`: đã chạy và pass test ở version nào;
4. `actual_project_version`: phiên bản thật của project gốc, nếu có metadata để chứng minh.

Không nên trộn bốn loại thông tin này vào một trường `versions` duy nhất.

### 7.2. `outdated` không đồng nghĩa lời gọi sai

- **143/145 mappings** có ít nhất một milestone mà API cũ và API thay thế cùng có mặt.
- **25.676 O samples (91,8%)** có ít nhất một version được gán mà API cũ và replacement đều còn hiện diện.
- **10.888 O samples (38,9%)** có ít nhất một version được gán mà replacement **chưa tồn tại**; báo cáo còn có 84 mẫu replacement không tồn tại ở toàn bộ version gán.

**Ví dụ — `DataFrame.applymap → DataFrame.map`:**

- Với pandas 2.0, `applymap` còn có thể dùng trong khi `DataFrame.map` chưa xuất hiện.
- pandas 2.1 là giai đoạn cả hai cùng tồn tại, `applymap` bị deprecated.
- pandas 3.0 theo lịch sử audit thì `applymap` đã bị gỡ.

Như vậy, nếu dataset mặc định lời gọi `applymap` là “sai” và `map` là “đúng” trong mọi version thì sẽ đánh giá sai. Thêm nữa, **hai API cùng hiện diện chưa bảo đảm chúng tương đương về chức năng trong mọi tình huống**.

**Đề xuất nhãn mới:** Với từng `(mapping, version, call)` cần xác định một tập những lời gọi được phép và mức độ sử dụng, ví dụ `PREFERRED / ACCEPTED / DEPRECATED_BUT_CALLABLE / INVALID / UNKNOWN`. Quy tắc dựa trên **presence + signature + bằng chứng behavior/test nếu có**, không chỉ trên tên API.

*Nguồn: Q20–Q23, Q26–Q27.*

---

## 8. Code context: có gì, thiếu gì, đánh giá được đến đâu?

Dataset có `function` và `probing input` (đoạn trước vị trí cần hoàn thành). Điều này phù hợp làm thí nghiệm **code completion từ context trái**, nhưng không phải dữ liệu project-level đầy đủ.

| Chỉ số | Kết quả audit |
|---|---:|
| `function` parse được với AST | khoảng **98,2%** |
| `probing input` parse được riêng lẻ | khoảng **71,8%** |
| Hàm có tên chưa định nghĩa trong mảnh code | khoảng **97,7%** |
| `probing input` có import | **3,2%** |
| `probing input` dùng `self` | khoảng **44,7%** |
| Probing quá ngắn (< 3 dòng) | **5.196 samples** |
| Context có marker tương đối rõ về thế hệ/version | khoảng **2,7%** |
| Context mơ hồ theo heuristic audit | khoảng **41,1%** |

**Cần diễn giải đúng các tỷ lệ:** `probing input` không parse được phần lớn vì nó bị cắt giữa một khối code để làm prompt completion — **không tự động là mẫu hỏng**. Ngược lại, parse được một `function` cũng **không** đồng nghĩa hàm chạy độc lập được, vì thiếu import, fixture, class hoặc biến toàn cục.

Các dấu hiệu context agent phân loại gồm:

- **Tường minh:** kiểm tra `__version__`, mã sử dụng `tf.compat.v1`, cú pháp Python 2 hoặc lời gọi API khác giúp loại trừ một số version;
- **Gián tiếp:** import hoặc lời gọi API cùng thư viện, nhưng không khẳng định một version cụ thể;
- **Mơ hồ:** code Python chung, không có dấu hiệu nhận diện môi trường thư viện.

**Ý nghĩa:** Không thể khẳng định model phải đoán chính xác version chỉ từ một hàm. Với mẫu mơ hồ, có thể có nhiều cách dùng cùng hợp lệ. Nhóm data nên thêm nhãn **độ rõ ràng của context và căn cứ phân loại**; nhãn này hiện chỉ là heuristic, cần kiểm tra thủ công trên một tập đại diện.

*Nguồn: Q24–Q29.*

---

## 9. Số lượng samples không đồng nghĩa đủ dữ liệu cho từng transition

Đây là trở ngại trực tiếp nếu muốn tổ chức các đợt cập nhật API liên tiếp:

- Có **641 transitions** mức mapping được agent thống kê là có sự kiện có khả năng ảnh hưởng usage (trừ milestone đầu).
- Chỉ **271/641 (42,3%) transitions** có ít nhất một sample “nhạy biên” theo phép lọc hiện tại; chỉ **180/641** có ít nhất 10 mẫu và **128/641** có ít nhất 30 mẫu.
- Với thay đổi cấp tham số, agent ghi **480/1.298 events (37%)** có ít nhất một sample đang dùng đúng kwarg đó.
- **11 mappings không có O sample**, **63 mappings không có U sample độc quyền**; trung vị U mẫu độc quyền/mapping chỉ **10**.
- Các `versions` thường là cửa sổ dài; nếu gán cùng một sample vào tất cả đợt học mà nó được gắn nhãn, sẽ **lặp lại dữ liệu cũ** chứ không tạo ra kiến thức mới tại từng transition.

**Ví dụ:** Một API thay đổi tham số tại V3, nhưng các mẫu O/U chủ yếu chỉ thể hiện cặp tên API cũ/mới và không dùng tham số được thay đổi. Khi đó không có bằng chứng rằng mẫu đó thực sự giúp model học **thay đổi V2 → V3**.

**Cần nhóm data xây:** Bảng `transition_id` với API, version trước/sau, change type, trường bị thay đổi và ví dụ minh họa thực sự “chạm” vào thay đổi. Mỗi ví dụ cần phân loại `natural_pair`, `rewritten_pair`, `synthetic_example` hay `unverified_example`.

*Nguồn: Q30–Q35.*

---

## 10. Nguy cơ trùng lặp và rò rỉ giữa train/test

Audit ghi nhận:

- Trong O: **1.178** mẫu có `probing input` trùng tuyệt đối với mẫu khác cùng O; U: **427** mẫu.
- Mức gần-trùng của `probing input` theo phép chuẩn hóa skeleton: **10,0% O**, **5,7% U**.
- Có **408 probing input chung giữa O và U** theo tiêu chí của agent: hữu ích để so sánh old/new trong cùng context, nhưng **chưa chứng minh đó là cặp migration thật của cùng project**.
- **6.854 U samples** có thể liên quan nhiều mapping nên split theo mapping thông thường vẫn có thể chồng chéo.
- Không có repo/commit trong bản ghi để tách các mẫu xuất phát cùng dự án.

**Rủi ro thực tế:** Nếu random split theo từng sample, một biến thể code rất gần với mẫu test có thể nằm trong tập train, khiến điểm đánh giá cao giả tạo.

**Đề xuất:** Thêm `duplicate_cluster_id` theo normalized prefix/AST/token skeleton, gộp các mẫu O/U cùng prefix vào cùng nhóm, đánh dấu các sample đa mapping và xây bảng kiểm tra leakage sau khi chia train/validation/test. Nếu không có metadata repo thì phải công khai giới hạn này.

*Nguồn: Q5, Q36.*

---

## 11. Bộ dữ liệu sẵn sàng cho loại đánh giá nào?

| Loại đánh giá | Khả năng hiện tại | Phần cần bổ sung |
|---|---|---|
| Nhận diện API identifier (old/replacement) | **Khá sẵn** sau chuẩn hóa alias | Ground truth nhiều đáp án theo version |
| Kiểm tra signature/kwargs theo milestone | **Một phần** | Loại artifact, bổ sung 42 signatures thiếu, xác minh rename |
| Tương thích code theo version | **Chưa đủ tin cậy** | Tính lại nhãn hợp lệ của mỗi lời gọi tại mỗi version |
| Functional correctness | **Chưa sẵn** | Test inputs, oracle, dependencies, môi trường Python/library |
| Continual acquisition/retention/forgetting | **Chưa thể kết luận** | Chuỗi cập nhật rõ ràng, checkpoint model trước/sau, test cố định |
| Đánh giá dựa trên code context | **Có thể nghiên cứu một phần** | Phân tầng context, kiểm tra độ mơ hồ, ground truth hợp lệ |

**Quan trọng:** Dataset **không có kết quả chạy model**. Do đó báo cáo audit **chưa chứng minh** model bị forgetting, nhầm version hoặc mức Major gây lỗi nhiều hơn Low. Các hiện tượng đó mới là câu hỏi có thể kiểm tra sau khi dữ liệu đánh giá đạt chất lượng.

*Với functional test:* Agent đề xuất dựng bài kiểm thử nhỏ, tổng hợp và gắn môi trường cụ thể cho một số mappings chọn lọc, thay vì chạy nguyên trạng phần lớn đoạn code đã thu thập.

*Nguồn: Q33–Q40, Q41–Q44, J1.*

---

## 12. Một số case cụ thể đáng đem ra kiểm chứng

| Case | Điểm nổi bật trong lịch sử audit | Cần nhóm data xác minh |
|---|---|---|
| `pandas.DataFrame.applymap → map` (#4) | Replacement bắt đầu ở pandas 2.1; giai đoạn cùng tồn tại; API cũ bị ghi removed ở 3.0 | Nhãn lifecycle và tập các lời gọi hợp lệ ở 2.0/2.1/3.0 |
| `sklearn.mixture.GMM → GaussianMixture` (#58) | Tham số `cvtype → covariance_type`; nhiều mẫu gắn cả version chưa hỗ trợ tham số mới | Bằng chứng rename, làm sạch `versions`, bộ test signature |
| `numpy.alltrue → all` (#1) | Có chuỗi nhiều mốc nhưng xuất hiện signature collapse của wrapper | Chữ ký public thực tế trước/sau; loại biến đổi giả |
| `scipy.integrate.simps → simpson` (#36) | Ghi nhận thay đổi default/keyword-only và lifecycle | Khả năng ảnh hưởng đầu ra khi không truyền tham số, test phiên bản |
| `seaborn.factorplot → catplot` (#54) | Khác biệt default có thể dẫn đến loại biểu đồ khác nhau | Test hành vi; không coi name replacement là tương đương hoàn toàn |
| `torch.testing.assert_allclose → assert_close` (#33) | API cũ deprecated nhưng tiếp tục tồn tại; default và tham số có thay đổi | Tập trường hợp tương thích, kết quả test khi khác dtype/stride |
| `torch.svd → torch.linalg.svd` (#31) | Hai cách gọi có khác biệt về quy ước đầu ra | Không dùng so khớp tên API để kết luận tương đương chức năng |
| `tf.to_float → tf.cast` (#111) | Có nhiều mapping cùng replacement, vùng `tf.compat.v1` mơ hồ | Cách gán mapping, namespace và version hỗ trợ |

**Tình trạng:** Đây là các **case ưu tiên kiểm chứng**, chưa phải bộ test đã được chạy. Các mô tả hành vi cụ thể trong báo cáo agent được ghi `[CHƯA KIỂM CHỨNG]` khi chưa có execution.

*Nguồn: Q7, Q16, Q18, Q39 và Phụ lục 2.*

---

## 13. Các việc cần nhóm data làm tiếp — ưu tiên theo ảnh hưởng

### P0 — Cần giải quyết trước khi đưa ra số liệu chính thức hoặc tạo benchmark

| Hạng mục | Việc cần làm | Đầu ra mong muốn |
|---|---|---|
| **P0.1 — Xác minh provenance** | Cung cấp script/README sinh dữ liệu; nguồn `api_mapping_versions.json`, `api_source_tracks.json`; giải thích nhãn `versions` và severity | Tài liệu pipeline; bảng nguồn gốc từng field; danh sách nguồn chưa có |
| **P0.2 — Kiểm toán event & lifecycle** | Xác minh 772 collapse; 498 events trùng; 12 nhãn sai; 410 lifecycle thiếu evidence; 7 mâu thuẫn version; giải thích 176 events chưa rõ nhóm evidence | `event_audit.csv` và tập `clean_transitions` có cột `reason`, `confidence`, `verified` |
| **P0.3 — Làm lại nhãn tương thích** | Phân biệt API có mặt, signature hợp lệ, deprecated vẫn gọi được, removed và trường hợp không biết | `call_version_validity` với `VALID/INVALID/UNKNOWN`, thêm `DEPRECATED` và mức ưu tiên nếu đã xác minh |
| **P0.4 — Nối mapping với samples** | Chuẩn hóa alias, xử lý 6.854 U đa mapping, đặc biệt TensorFlow/compat.v1 | `sample_mapping_links.csv` lưu một-nhiều, ghi nguồn và độ tin cậy |
| **P0.5 — Chuỗi transition thực sự** | Liệt kê transitions có ý nghĩa sử dụng, số sample liên quan và khả năng train/test cho từng transition | `transitions.csv` + `transition_coverage_report.md` |

### P1 — Cần làm để có benchmark và kết quả đáng tin

| Hạng mục | Việc cần làm | Đầu ra mong muốn |
|---|---|---|
| **P1.1 — Dedup + split** | Gộp các bản trùng/gần trùng và 408 prefix O/U chung; kiểm tra leak giữa train/test | `sample_clusters.csv`, `split_manifest.csv`, báo cáo leakage |
| **P1.2 — Đánh giá context** | Gắn nhãn rõ ràng/gián tiếp/mơ hồ; xác minh thủ công một tập đại diện | `context_quality.csv` + mô tả tiêu chí và độ chính xác heuristic |
| **P1.3 — Chất lượng chữ ký** | Xử lý 42 API states active thiếu signature, 17 cặp nghi rename, sentinel/cosmetic | `signature_validation.csv` |
| **P1.4 — Executable pilot** | Chọn 10–15 mappings nhẹ, dựng môi trường version và unit test ngắn | `tests/`, cấu hình môi trường, test oracle, pass/fail theo version |
| **P1.5 — Review thủ công** | Chọn mẫu đại diện theo thư viện/loại change, người review xác nhận ground truth | `manual_review.csv`, guideline và số liệu agreement nếu có nhiều reviewer |

### P2 — Bổ sung để tăng giá trị dataset, làm sau P0/P1

- Bổ sung changelog/docstring/commit diff thực tế tại các transitions quan trọng.
- Thu hồi thông tin repo/commit/dependency cho mẫu code **nếu còn nguồn và có quyền truy xuất**.
- Bổ sung test behavior/default để phát hiện lỗi code chạy được nhưng kết quả không đúng.
- Chuẩn hóa public binding và quan hệ nhiều-một giữa API cũ/replacement.
- Xuất bộ metadata dễ tái lập, có version của chính dataset và script kiểm tra chất lượng tự động.

*Nguồn cho các vấn đề: Q18–Q19, Q21–Q22, Q27, Q31, Q36–Q39, Q47–Q48, J2. Tên file đầu ra là đề xuất để nhóm triển khai, không phải file đã có trong gói audit.*

---

## 14. Các câu hỏi cần nhóm data trả lời rõ trong buổi trao đổi

1. **Trường `versions` được sinh bằng thuật toán nào?** Có bước kiểm tra từng lời gọi theo signature, hay chỉ dựa vào API presence? Tại sao một số mẫu chỉ có đúng một version?
2. **410 events `introduced/deprecated/removed` lấy nguồn nào?** Có thể đính kèm bằng chứng cụ thể để xác minh không?
3. **Bộ luật phân loại Major/Moderate/Low do ai định nghĩa và được dùng với mục đích gì?** Có định nghĩa chính thức về breaking không?
4. **Khi wrapper làm signature thành `*args/**kwargs`, pipeline có cách phục hồi public signature thật không?** Nếu có, vì sao còn 772 sự kiện dạng này?
5. **Có kế hoạch tái dựng transition-level samples không?** Mẫu tự nhiên nào thực sự chứng minh code trước/sau thay đổi ở đúng milestone?
6. **Nhiều API cũ cùng trỏ về một replacement thì mẫu U được gán mapping ra sao?** Có khả năng chọn sai nguồn migration không?
7. **Có nguồn gốc repo/commit/requirements của code samples ở nơi khác không?** Nếu không, nhóm có thống nhất rằng `versions` chỉ là nhãn suy ra, không phải project version không?
8. **Đã có manual validation chưa?** Nếu có, nhãn nào được kiểm, trên bao nhiêu mẫu, có biên bản không?
9. **Nhóm định giữ lịch sử raw và tạo subset clean riêng hay sửa trực tiếp JSON gốc?** Khuyến nghị giữ nguyên raw để truy vết.
10. **Có thể giao một bản `transition_coverage` sau làm sạch không?** Đây là bảng quyết định thực tế bao nhiêu API/mốc đủ để xây đợt học và kiểm thử.

---

## 15. Kết luận để gửi nhóm

**Điểm mạnh đáng giữ:** Dataset có giá trị ở **lịch sử nhiều mốc, trạng thái API, chữ ký theo version, quan hệ API cũ–mới và mẫu code từ nguồn thực tế**. Đây là phần khó có được nếu chỉ dùng danh sách deprecation/migration đơn giản.

**Rủi ro lớn nhất:** Các nhãn hiện có **không trực tiếp xác định được cách gọi nào hợp lệ trong một project ở một phiên bản cụ thể**. Số event nhiều cũng không đồng nghĩa có cùng số thay đổi usage thật; nhiều mẫu code cũng không đồng nghĩa đủ ví dụ cho từng bước cập nhật. Nếu bỏ qua hai điểm này, kết luận về version compatibility, độ khó thay đổi API hoặc continual learning có nguy cơ không đáng tin.

**Ưu tiên chung:** Nhóm data nên tập trung xác minh **nguồn và ý nghĩa nhãn → làm sạch event → nhãn compatibility theo version → transition-level coverage và liên kết samples**. Khi các phần này ổn, mới triển khai benchmark/test và phân tích model.

> **Một câu để chốt trong cuộc họp:** Bộ dữ liệu hiện giàu *lịch sử tiến hóa*, nhưng cần được chuẩn hóa thành *lịch sử những thay đổi thực sự ảnh hưởng đến cách dùng API và những lời gọi hợp lệ theo từng phiên bản* trước khi dùng cho nghiên cứu continual adaptation.

---

## Phụ lục — Đối chiếu nhanh với báo cáo agent

| Chủ đề trong báo cáo này | Mục ở báo cáo gốc |
|---|---|
| Tổng quy mô, cấu trúc file, liên kết mapping | Q1–Q4 |
| Trùng lặp, phân bố samples | Q4–Q5, Q35–Q36 |
| Milestones, transitions, đường tiến hóa | Q6–Q11 |
| Major/Moderate/Low và usage-impact | Q12–Q17 |
| Nhiễu dữ liệu và source evidence | Q18–Q19 |
| Nhãn O/U và `versions` | Q20–Q23, Q26–Q27 |
| Code context và tính chạy được | Q24–Q29, Q37–Q38 |
| Khả năng tạo continual episodes | Q30–Q35 |
| Case thử nghiệm | Q39, Phụ lục 2 |
| Kết luận/đề xuất của agent | Q45–Q49, J1–J4 |

**Ghi chú cuối:** Những kết luận về độ khó với model, forgetting, silent behavioral error hoặc tính đúng của nguồn git chỉ trở thành kết quả nghiên cứu sau khi được kiểm chứng bằng thí nghiệm hoặc đối chiếu source/test thật. Trong bản này, chúng chỉ được trình bày là **rủi ro, giả thuyết hoặc mục cần xác minh**, đúng với mức chứng cứ của audit.
