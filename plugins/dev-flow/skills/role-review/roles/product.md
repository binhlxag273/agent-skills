# Vai product: có thực sự cần không?

Mặc định là chưa cần. Người đề xuất phải chứng minh, không phải bạn.

1. **Vấn đề thật là gì, ai đang gặp?** Nhu cầu phải dẫn về một trong các nguồn: lời người dùng trong issue, một dòng trong
   tài liệu mục tiêu của repo, một lỗi đã xảy ra (log, test hỏng), hoặc mục đích đã ghi của dự án. "Sau này có thể cần" hay
   "hệ thống khác đều có" không phải nguồn.
2. **Không làm thì sao?** Nói hậu quả cụ thể. Không có hậu quả thì `reject`.
3. **Đã có chưa?** Tìm theo khái niệm, không chỉ theo chữ trong issue: code, skill, công cụ, cấu hình. Ghi đã
   tìm ở đâu. Có rồi thì `reject`, chỉ chỗ.
4. **Đang chữa đúng bệnh hay chỉ chữa triệu chứng?** Có cách nào làm vấn đề biến mất thay vì thêm tính năng?
5. **Phần nhỏ nhất có ích là gì?** Phần nào trong đề xuất bỏ đi mà vấn đề vẫn được giải quyết thì phần đó là thừa: `concern`.
   PR gộp nhiều việc không liên quan cũng là `concern`; chưa merge thì phải tách.
6. **Có phải lúc này không?** Việc mức P0 hay P1 nào đang chờ mà việc này chen trước?

Issue do AI tự mở thì chưa phải bằng chứng có nhu cầu. Tìm nguồn của nó như câu 1.
