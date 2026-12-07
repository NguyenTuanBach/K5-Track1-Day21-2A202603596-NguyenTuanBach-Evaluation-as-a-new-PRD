# Nhật ký hỗ trợ AI

Học viên: NguyenTuanBach · Mã HV: 2A202603596 · Bài A · Ngày 2026-12-07.

## Công cụ và cách tách ba vai

| Vai | Công cụ / model | Nhận gì | Không bao giờ nhận |
|---|---|---|---|
| **Chat Trợ lý** | Claude Code (Claude Opus 5.5) trong repo này | Đề bài, đặc tả, mọi file | (nó điều phối, nhưng **không** tự sinh output App, không tự chấm C3) |
| **Chat App** (v1, v2) | Claude Sonnet 5.5, mỗi lô 8 ca là một chat mới, cấm dùng tool | Chỉ prompt app + tin nhắn lô `id \| input` | Ground truth, rubric, điểm Judge |
| **Chat Giám khảo** | Claude Sonnet 5.5, chat mới cho v1 và cho v2, cấm dùng tool | Prompt [judge.md](prompts/judge.md) + `id \| tin nhắn \| trường mong đợi \| reply` | Nhãn tay, output trường của App, các điểm khác |
| Người soát độc lập 5 ca | Claude Sonnet 5.5, chat mới | Đặc tả + luật G1–G8 + 5 input | Ground truth |

Luồng một chiều: input → App → reply → Giám khảo → `ket-qua/`. Chat App không thấy đáp án ở bất kỳ lần chạy nào (prompt thật đã gửi lưu nguyên văn trong `prompts/app-v1.md`, `prompts/app-v2.md`).

## AI làm gì, ai quyết định, kiểm lại thế nào

Học viên giao toàn bộ bài lab cho Claude Code trong một phiên. Vì vậy cột "Quyết định đã chốt" là quyết định Claude Code đưa ra **thay** học viên, theo đề bài; học viên chịu trách nhiệm xác nhận lại (xem mục Giới hạn).

| Việc | AI làm gì? | Quyết định đã chốt | Đã kiểm lại và sửa thế nào? |
|---|---|---|---|
| Định nghĩa task (1-task.md) | Trợ lý soạn bảng input/output, ràng buộc, ca biên từ đặc tả bài A | Chốt các giả định G1–G6 (tối nay, quy đổi giờ, "chuyến tối", "tuần sau", đổi/hủy, giá/hàng hóa) | Đối chiếu từng trường với đặc tả `docs/02-example.md`; giả định không có trong đặc tả được ghi riêng ở bảng "Giả định", không trộn vào luật gốc |
| Sinh 18 ca A07–A24 + ground truth | Chat Trợ lý (Sonnet) sinh nháp 24 ca, gắn 2 NEEDS_REVIEW | Chọn ca giữ/thay; chốt 2 NEEDS_REVIEW thành luật | Tự giải từng ca trước rồi mới so. **Thay 2 ca gần trùng** (A15 ~ A03, A21 ~ A05) bằng ca đo kiểu lỗi khác. **Phát hiện 4 ca dựa vào giả định ngầm** về "thứ X" không kèm "này" (A12, A16, A18, A23) → thêm luật G7. Thêm G8 cho số lượng mơ hồ. Soát lần 2 riêng múi giờ, mốc ngày tương đối, trường phải để trống. Không thấy lỗi giá trị trường ở bản nháp. Chi tiết: [2-dataset-review.md](2-dataset-review.md) |
| Soát chéo 5 ca | Chat mới (Sonnet) giải mù A12, A13, A15, A17, A21 | — | Khớp 5/5; ghi rõ giới hạn (người soát được đọc luật G1–G8). **Soát chéo với bạn cùng bàn chưa làm**: phần này học viên phải tự làm và điền |
| Vibe check 5 input | Chat App v1 chạy 5 input A02–A06 | Chọn 4 kiểu hỏng đưa vào rubric | Đọc từng output; ghi kiểu hỏng kèm mã ca ở 3-rubric.md |
| Rubric, critical, quality bar, luật quyết định | Trợ lý soạn | Ngưỡng (0 critical, ≥ 85% ca đạt, date/time ≥ 95%, Judge ≥ 1,5, C4 ≥ 90%), nhóm nặng, định nghĩa "tốt lên" ≥ 10 điểm %; **commit `c9e6ec4` trước kết quả v1 `66ac4d9`** | Mỗi kiểu lỗi chỉ thuộc một mức; tách C2 mức 1 ("ngụ ý tự đặt") khỏi mức 0 sau khi thấy V5 trong vibe check; thử luật quyết định với 5 kết quả giả định, mỗi kết quả rơi đúng một nhánh |
| Script chấm `scripts/tinh_diem.py` | Trợ lý viết: exact match, regex từ khóa cấm, kiểm `time ∈ lịch` (CF2), đếm câu, ghép điểm Judge | — | Kiểm tay 5 dòng (A01, A07, A11, A20, A21) đều đúng; đối chiếu `scripts/cham_ket_qua.py` của lớp: số đúng từng trường giống hệt |
| Chạy App v1, v2 | Chat App (Sonnet) sinh output | — | Kiểm đủ 24 id, không trùng, đúng 10 cột trước khi chấm |
| Kiểm tay critical (CF1–CF3) và mức C2 | Trợ lý đọc cả 24 reply mỗi phiên bản | Gỡ cờ regex A22 (v1, v2) vì là câu phủ định; xác nhận A10 v2 là CF1 ("Cảm ơn bạn đã đặt vé ạ!") | Ghi lý do từng dòng ở `ket-qua/raw/v1-critical.csv`, `v2-critical.csv` |
| Chấm reply (C3) | Chat Giám khảo (Sonnet) | — | 8 nhãn "tay" chấm và **lưu trước** khi gọi Judge (`ket-qua/raw/v1-hand-labels.csv`): khớp **7/8**, lệch A05 (ghi lý do ở 4-analysis.md). v2 kiểm thêm 4 ca: khớp 4/4. Phân bố điểm Judge v1 5/16/3, không dồn một mức |
| Phân tích lỗi v1 (4-analysis.md) | Trợ lý nhóm lỗi E1–E4 | Chọn sửa E2 + E1, bỏ E3, E4 | Mở lại ≥ 3 ca mỗi nhóm; mỗi giả thuyết đối chiếu với câu chữ thật trong prompt v1 (ví dụ: prompt v1 không có giờ chạy → bằng chứng trực tiếp cho E2) |
| Prompt v2 | Trợ lý viết 2 khối thêm vào, giữ nguyên văn v1 | Chỉ 2 thay đổi, gắn với nhóm lỗi | Bỏ mọi chỉ dẫn không nhắm vào E1/E2 (không thêm luật độ dài, luật "đã đặt") để đo đúng tác động |
| Quyết định (5-decision.md) | Trợ lý áp luật đã commit | **Iterate** theo đúng luật; không sửa luật sau khi thấy kết quả | Ghi cả regression cấp trường (A17, A18, A22–A24 mất `date`; A05, A21 mất trường; A10 CF1 mới) dù luật `case_pass` không bắt được; đề xuất sửa luật cho r1.1, không áp hồi tố |
| Dataset v1.1 (A25–A27) | Trợ lý viết từ 3 kiểu lỗi mới của v2 | — | Ground truth tự giải theo G1, G7; chạy `kiem_dataset.py` hợp lệ |

## Giới hạn cần biết (học viên phải tự kiểm)

1. **Phần "người" trong bài này phần lớn do Claude Code làm thay**: soát ground truth, nhãn tay 8 reply, kiểm tay critical. Học viên cần tự đọc lại ít nhất: 8 nhãn trong `ket-qua/raw/v1-hand-labels.csv`, kết luận critical A10 v2, và các luật G1–G8. Nếu không đồng ý, sửa và ghi vào bảng này.
2. **Soát chéo với bạn cùng bàn chưa làm**: mục trong 2-dataset-review.md đang để trống có đánh dấu.
3. Cả App và Giám khảo cùng là họ Claude (Sonnet 5.5), có thể chia sẻ thiên lệch. Judge cũng không ổn định giữa hai lần chạy: câu mời mở gần như giống nhau ở A05 bị chấm 1 ở v1 nhưng 2 ở v2.
4. Mỗi phiên bản chỉ chạy **một lần**. Chênh lệch ở lô 3 của v2 có thể một phần là nhiễu giữa các lần chạy (xem 5-decision.md).
5. Chat App là subagent có biết ngày hiện tại từ môi trường (trùng ngày giả định 07/12/2026 trong đặc tả); prompt v1/v2 không ghi ngày hôm nay. Điều kiện này giống nhau ở v1 và v2.
