# Khi người dùng hỏi "có cần X không, thuyết phục tôi"

X là một công cụ, thư viện hay cơ chế đã chọn (vd gVisor cho sandbox). Người dùng không xin bảo vệ X; họ xin lý lẽ để
quyết. Thuyết phục bằng sự thật, kể cả khi sự thật là "không cần X".

1. **Tách hai câu.** "Có cần làm việc này không" (vai product) khác "có cần đúng X không" (vai architect, phần B). Trả lời
   riêng từng câu. Câu thứ nhất thường là có, câu thứ hai thường là "chưa chắc": nói ra như vậy.
2. **Bắt đầu từ cái mất, không từ X.** Không có X thì ai làm được gì, lộ cái gì: khoá trong `.env`, dữ liệu người dùng,
   database. Trỏ `file:dòng` cho từng điều. Rủi ro hôm nay khác rủi ro khi có điều kiện mới (vd cài skill của người
   khác): nói rõ đang ở trường hợp nào.
3. **Lớp chặn hiện có đã đủ chưa?** Nêu nó chặn được gì và không chặn được gì. Ví dụ: người duyệt thấy tên script và
   đối số, không thấy code.
4. **Bảng so.** Ít nhất ba cách: không làm gì, cách đơn giản nhất chạy được, và X. Mỗi cách một dòng, cột là điều chặn
   được, cái giá (thời gian, cài đặt, nền tảng chạy được), và điều nó không làm được.
5. **Đo, đừng ước.** Con số kiểm được bằng một lệnh thì chạy lệnh đó, ghi kết quả (vd thời gian khởi động mỗi lần chạy).
   Chưa đo thì ghi "chưa đo".
6. **Cái giá đã gặp thật.** Lỗi, chỗ phải lách, CI không chạy được, nền tảng không hỗ trợ: kể cả khi nó làm X kém đi.
7. **Nói thẳng nếu chính mình nghiêng cách khác.** Đã làm X vì issue chốt vậy mà giờ thấy cách khác hợp hơn thì nói rõ
   cả hai: vì sao đã làm, vì sao giờ nghiêng cách kia.
8. **Kết bằng đề xuất có bậc.** Thứ nên giữ dù chọn gì (thường là khung: chính sách, giới hạn), lựa chọn thay thế và cái
   giá đổi sang, và khi nào thì không cần gì cả. Kèm một câu hỏi duy nhất mà câu trả lời đổi được đề xuất.
9. **Có lối tắt cho lúc dev.** Cơ chế làm chậm hay khó cài thì đề xuất luôn công tắc bật/tắt (mặc định bật, tắt bằng biến
   trong `.env`), để không ai phải chọn giữa an toàn và tiện.

Không dùng `approve`/`reject` ở đây trừ khi được nhờ review; đây là câu trả lời cho người quyết.
