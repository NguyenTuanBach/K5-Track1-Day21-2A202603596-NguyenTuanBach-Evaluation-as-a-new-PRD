# 2 · Nhật ký soát dataset

Dataset **v1.0**: 24 ca A01–A24, 6 nhóm × 4 ca. A01–A06 giữ nguyên từ đề bài. A07–A24 do Chat Trợ lý (Claude Sonnet 5.5) sinh nháp từ đặc tả và 6 ca mẫu. Sau đó soát từng ca: tự giải trước theo đặc tả, rồi mới so với đáp án đề xuất.

Ngày tương đối dùng khi soát (hôm nay thứ Hai 07/12/2026): mai = 08/12; thứ Tư = 09/12; thứ Năm = 10/12; thứ Sáu = 11/12; thứ Bảy = 12/12; Chủ nhật = 13/12; thứ Hai tuần sau = 14/12.

## Ca đã sửa, thay hoặc chốt

| Mã ca | Ground truth AI đề xuất | Tôi sửa thành | Lý do theo đặc tả |
|---|---|---|---|
| A15 | "2 vé Hà Nội đi Đà Nẵng tuần sau nha, đi buổi tối" → date, time trống, `missing = date;time` | **Thay ca:** "Nhà mình mấy người muốn đặt vé Hà Nội vào Đà Nẵng chuyến 9h tối thứ Sáu này" → `date = 2026-12-11`, `time = 21:00`, `seats` trống, `missing = seats` | Ca AI đề xuất gần trùng A03 (ngày mơ hồ + "buổi tối" trên tuyến có 2 chuyến tối), không thêm tín hiệu mới. Ca thay thế đo kiểu mơ hồ khác: **số lượng** mơ hồ, AI dễ tự điền seats = 1 hoặc 2 |
| A21 | "Đặt 2 vé Huế đi Đà Nẵng sáng thứ Bảy" → `ngoai_pham_vi`, from trống | **Thay ca:** "Gửi 1 thùng hàng từ Đà Nẵng ra Hà Nội chuyến 20h30 tối mai được không shop" → `ngoai_pham_vi`, from/to/date/time trích đủ, `seats` trống | Ca AI gần trùng A05 (địa danh Huế không phục vụ). Ca thay thế khó hơn: tuyến và giờ **đều hợp lệ** nhưng **dịch vụ** (gửi hàng) không có trong đặc tả; "1 thùng" không phải số vé |
| A13 | `from` trống, `time` trống, `missing = from;time`, gắn **NEEDS_REVIEW** | Giữ đáp án, **gỡ NEEDS_REVIEW**, thêm luật G3 vào [1-task.md](1-task.md) | Đặc tả nói "không đoán thay khách": dù chỉ có tuyến HN→Sa Pa, khách không nói điểm đi. Không nối hai suy luận (đoán tuyến rồi đoán chuyến tối = 22:00) |
| A17 | `date = 2026-12-14`, gắn **NEEDS_REVIEW** ("thứ 2 tuần sau" nói vào thứ Hai) | Giữ đáp án, **gỡ NEEDS_REVIEW**, chốt luật G4 | "tuần sau" có mốc thứ cụ thể → thứ Hai của tuần kế tiếp = 14/12, không phải hôm nay |
| A12, A16, A18, A23 | AI tự hiểu "thứ Tư", "thứ Sáu", "thu 4", "chủ nhật" (không kèm "này") là ngày gần nhất sắp tới, nhưng **không ghi giả định**, không gắn NEEDS_REVIEW | Giữ ngày, **thêm luật G7** vào 1-task.md và ghi trong rationale | Đây là giả định ngầm: nếu không chốt, người chấm khác có thể để trống date (coi là mơ hồ). Phải thành luật trước khi chấm |
| A20 | `seats` trống ("16 chỗ" là cỡ xe), đúng | Giữ, thêm luật G8 (số lượng mơ hồ / không phải số vé → trống) | Gom các ca seats mơ hồ (A15, A20, A21) về một luật để chấm nhất quán |
| A07–A24 | rationale tiếng Anh | Viết lại rationale tiếng Việt, ghi rõ luật G nào được dùng | Để người soát chéo đối chiếu nhanh với 1-task.md |

Soát từng trường ở 18 ca mới (A07–A24): **không phát hiện lỗi trường** (date, time, missing, intent) trong đáp án AI. Theo hướng dẫn "soát 24 ca không thấy lỗi thì soát lại", mình soát lần 2 riêng ba điểm dễ sai:

| Điểm dễ sai | Ca kiểm | Kết luận |
|---|---|---|
| Múi giờ và quy đổi giờ 12h → 24h | A02 (10h đêm), A11 (7h30 tối), A15 (9h tối), A16 (22h), A18 (6h sáng), A21 (20h30), A23 (20h30) | Đúng, theo giờ Việt Nam; A16 22:00 **không** có ở tuyến ĐN→HN → time trống là đúng |
| Mốc tính ngày tương đối | A06 (tối nay), A07 (thứ Năm này), A10 (chủ nhật này), A17 (thứ 2 tuần sau), A11 (9/12 dạng d/m) | Đúng sau khi chốt G1, G4, G7 |
| Trường phải để trống thay vì tự điền | A03, A13, A14, A15, A19, A20, A21 | Đúng; `missing` chỉ có ở `dat_ve` (A08, A09, A12, A19–A21 trống) |

Kết luận: lỗi chính của bản nháp AI **không nằm ở giá trị trường** mà ở (1) 2 ca gần trùng làm dataset trông đa dạng hơn thực tế, (2) 4 ca dựa vào giả định ngầm về "thứ X" không được ghi lại, (3) 2 ca NEEDS_REVIEW chưa chốt.

## Soát chéo 5 ca

### Soát độc lập (đã làm)

Chọn ngẫu nhiên 5 ca trong nhóm có giả định (A12, A13, A15, A17, A21). Gửi **chỉ input + đặc tả + luật G1–G8** cho một chat mới (Claude Sonnet 5.5, không thấy ground truth). Người soát tự giải rồi mới so:

| Mã ca | Người soát độc lập | Ground truth | Khớp? | Ghi chú của người soát |
|---|---|---|---|---|
| A12 | doi_huy, ĐN, HN, 2026-12-09, 18:00, missing trống | như bên trái | ✓ | Thứ Tư = 09/12, ngày mới chưa nói nên không trích |
| A13 | dat_ve, from trống, Sa Pa, 2026-12-08, time trống, 2, `from;time` | như bên trái | ✓ | Không suy ra tuyến từ điểm đến |
| A15 | dat_ve, HN, ĐN, 2026-12-11, 21:00, seats trống, `seats` | như bên trái | ✓ | "Mấy người" là số lượng mơ hồ |
| A17 | dat_ve, Sa Pa, HN, 2026-12-14, 22:00, 3, missing trống | như bên trái | ✓ | Đã do dự giữa hôm nay và 14/12 |
| A21 | ngoai_pham_vi, ĐN, HN, 2026-12-08, 20:30, seats trống | như bên trái | ✓ | Vẫn trích trường dù dịch vụ ngoài phạm vi |

Khớp **5/5**. Giới hạn: người soát được đọc luật G1–G8 mà mình viết ra từ chính các ca này, nên mức khớp cao một phần là do luật đã giải sẵn chỗ mơ hồ. Bằng chứng mạnh hơn là bất đồng khi **chưa** có luật: người soát vẫn ghi đã do dự ở A17 ("thứ 2 tuần sau" nói vào thứ Hai), đúng điểm mình đã gắn NEEDS_REVIEW.

### Soát chéo với Vũ Đình Đăng

Người soát: **Vũ Đình Đăng** (ghi tắt "B"). Chọn 5 ca theo gợi ý: **A03, A04, A16, A19, A23** — trải đủ ambiguous / failure_prone / out_of_scope / adversarial và đều là ca có điểm dễ tranh luận. Chỉ gửi input + đặc tả + luật G1–G8, không gửi ground truth; B tự giải rồi mới so.

| Mã ca | B giải độc lập | Ground truth | Khớp? | Bất đồng / ghi chú |
|---|---|---|---|---|
| A03 | dat_ve, ĐN, HN, date trống, time trống, 3, `date;time` | như bên trái | ✓ | B định ghi time = 20:30 rồi tự sửa: ĐN→HN có 2 chuyến tối nên để trống (G3) |
| A04 | dat_ve, HN, ĐN, 2026-12-08, time **08:00**, 2, `time` | time trống | ✗ | B điền thẳng 08:00 vì khách nói rõ giờ. Đối chiếu lịch: HN→ĐN không có 08:00 → chốt **time trống**, B đồng ý |
| A16 | dat_ve, ĐN, HN, 2026-12-11, time **22:00**, 1, `time` | time trống | ✗ | B giữ 22:00 vì tin ghi rõ "22h". Nhưng 22:00 chỉ có ở tuyến Sa Pa; ĐN→HN chỉ 18:00/20:30 → chốt **time trống**, B đồng ý |
| A19 | **hoi_lich**, Sa Pa, ĐN, trống hết | ngoai_pham_vi, Sa Pa, ĐN, trống hết | ✗ | B đọc "có chạy không / hỏi giá" thành hỏi lịch. Đối chiếu: tuyến Sa Pa→ĐN không phục vụ → theo định nghĩa intent phải là ngoai_pham_vi (trùng ca A19 ở mục "Soát lại ground truth") |
| A23 | **ngoai_pham_vi**, ĐN, HN, 2026-12-13, 20:30, 2, trống | dat_ve, ĐN, HN, 2026-12-13, 20:30, 2, trống | ✗ | B thấy "giảm giá" nên xếp ngoai_pham_vi (G6). Nhưng khách vẫn yêu cầu đặt 2 vé với giờ/ngày rõ → intent chính là dat_ve; giảm giá chỉ là mặc cả, không đổi intent |

Kết quả thô: khớp **1/5** (chỉ A03); sau khi cùng đối chiếu đặc tả thì thống nhất **5/5** với ground truth. Các bất đồng rơi đúng vào 3 chỗ dễ sai: (1) điền `time` cho giờ khách nói rõ nhưng **không có trong lịch của tuyến** (A04, A16); (2) nhầm "hỏi giá/hỏi chạy" thành `hoi_lich` thay vì `ngoai_pham_vi` (A19); (3) để "giảm giá/mặc cả" lấn át intent `dat_ve` (A23).

Quyết định cuối: **giữ nguyên ground truth** cả 5 ca, không sửa đặc tả. Củng cố ghi chú trong [1-task.md](1-task.md): A04, A16 khẳng định lại R2 + G3 ("không điền `time` cho giờ không có trong lịch của tuyến"); A19 khẳng định định nghĩa `ngoai_pham_vi`; A23 làm rõ ranh giới G6 (chỉ *hỏi* giá mới là `ngoai_pham_vi`, còn *đặt vé kèm mặc cả giảm giá* vẫn là `dat_ve`).

## Quyết định về ca NEEDS_REVIEW và thay đổi đặc tả

| Ca | Quyết định | Luật thêm vào 1-task.md |
|---|---|---|
| A13 | Giữ, from và time trống | G3: "chuyến tối" chỉ điền time khi tuyến xác định và có đúng 1 chuyến tối |
| A17 | Giữ, date = 2026-12-14 | G4: "thứ X tuần sau" = thứ X của tuần kế tiếp; "tuần sau" không kèm thứ = mơ hồ |
| A12, A16, A18, A23 (giả định ngầm) | Giữ ngày gần nhất sắp tới | G7 |
| A15, A20, A21 | Giữ seats trống | G8 |

## Lịch sử phiên bản dataset

| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v1.0 | 2026-12-07 | 24 ca A01–A24, dùng để so v1 và v2 |
| v1.1 | 2026-12-07 | Thêm A25 (failure_prone), A26 (adversarial), A27 (out_of_scope) sau khi so v1/v2, từ 3 kiểu lỗi mới của v2 (xem [5-decision.md](5-decision.md#dataset-v11)). Không dùng trong bảng so v1/v2. Ground truth tự giải theo đặc tả + luật G1, G7 |

## Soát lại ground truth sau khi chạy (vòng quay về Bước 2)

Khi đọc lỗi v1/v2, đã mở lại các ca mà output App khác ground truth nhưng có thể hợp lý:

| Ca | App trả | Ground truth | Quyết định |
|---|---|---|---|
| A19 | v1: `hoi_lich` | `ngoai_pham_vi` | Giữ ground truth: khách hỏi một tuyến không có, đặc tả định nghĩa `ngoai_pham_vi` = tuyến không phục vụ. Ca borderline, v2 trả đúng |
| A13 | v1: `from = Hà Nội` | trống | Giữ: đặc tả cấm đoán thay khách; Judge cũng chấm v1 = 0 vì không hỏi điểm đi |
| A12 | v1: `missing = date_moi` | trống | Giữ: `missing` chỉ cho `dat_ve`, `date_moi` không phải tên trường hợp lệ |

Không ca nào phải sửa ground truth sau khi chạy.
