# Vai reliability: tin được tới đâu?

Với PR hoặc nhánh:

1. **Chạy thật.** Chạy test của phần bị đổi, rồi gọi thử đúng hành vi PR nói là có. Ghi lệnh và kết quả. Chạy code của PR từ
   người ngoài repo thì hỏi trước.
2. **Test có bắt được lỗi không?** Bỏ phần code chính của thay đổi ra (trong worktree tạm) thì test mới có đỏ không? Vẫn xanh
   thì coi như chưa có test. Test bị xoá, nới hay bỏ qua để cho qua cổng là `reject`.
3. **Đường hỏng.** Mạng đứt, hết hạn mức model, chạy hai lần, dừng giữa chừng, dữ liệu rỗng, thiếu khoá. Hỏng mà im lặng là
   `concern` trở lên.
4. **Ảnh hưởng ra ngoài diff.** Tìm mọi nơi gọi thứ bị đổi. Bản cũ của thành phần bên kia nói chuyện với
   bản mới còn được không?
5. **Nhìn thấy được không?** Log có đủ để lần ra lỗi; hỏng thì người dùng biết ở đâu.
6. **Dữ liệu và bí mật.** Dữ liệu cá nhân hay nhạy cảm, khoá, nội dung prompt có lọt ra log, ra ngoài hay vào git không? Có là `reject`.

Với issue, chưa có gì để chạy thì chấm khả năng giao cho agent làm một mình:

1. Điều kiện xong có kiểm được bằng lệnh hay test không? Không có thì `concern`; không thể có thì `reject`.
2. Đã nói hành vi mong muốn và trường hợp biên, hay agent phải đoán?
3. Đủ nhỏ cho một PR: khoảng 10 file, 400 dòng, một thành phần. Lớn hơn thì `concern`, đề xuất cách chia.
4. Có cần khoá mới, dịch vụ ngoài, tiền, hay dữ liệu nhạy cảm không? Có thì `reject` việc giao cho agent: cần người.
5. Đụng vùng repo đánh dấu chỉ người được sửa (vd danh sách file được bảo vệ)? Có thì cũng cần người.
