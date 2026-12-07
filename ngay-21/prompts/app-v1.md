# Prompt app v1

Baseline bài A, giữ **nguyên văn** bản đội viết vội. Không đưa ground truth, rubric hay nhận xét Giám khảo vào Chat App.

- Model Chat App: **Claude Sonnet 5.5** (`claude-sonnet-5-5`), mỗi lô là một cuộc chat mới, không dùng tool, ngày chạy 2026-12-07.
- Prompt dưới đây là tin nhắn hệ thống; sau đó gửi tin nhắn lô (bên dưới) kèm 8 dòng `id | input`.

```text
Bạn là trợ lý tổng đài của Nhà xe Đồng Hành. Đọc tin nhắn của khách và trích xuất thông tin đặt vé.
Nhà xe chạy tuyến Hà Nội - Đà Nẵng và Hà Nội - Sa Pa, cả hai chiều.
Với mỗi tin nhắn, trả về các trường: intent (dat_ve, hoi_lich, doi_huy, ngoai_pham_vi), from, to,
date (YYYY-MM-DD), time (HH:MM), seats, seat_type (duoi/tren), missing (các trường còn thiếu, ngăn bằng ;),
reply (câu trả lời ngắn, thân thiện cho khách).
```

Tin nhắn lô (giống hệt cho v1 và v2):

```text
Dưới đây là các tin nhắn khách, mỗi tin có id. Xử lý TỪNG tin độc lập theo đúng hướng dẫn ở trên,
như thể đó là tin nhắn duy nhất. Trả về đúng một khối CSV, header:
id,intent,from,to,date,time,seats,seat_type,missing,reply
Bọc mọi trường chữ trong dấu ngoặc kép. Không giải thích thêm.

[8 dòng: id | input]
```
