# Bàn giao thiết kế cho agent không có lịch sử chat

Dùng phần liên quan trong khung tài liệu hiện có. Không tạo thêm bước duyệt hay bắt mọi tính năng điền mọi mục.

## Trước khi đề xuất

- Đọc mục tiêu ban đầu, sửa đổi mới nhất, ảnh, phản biện và quyết định đã chốt. Lập bảng ngắn: quyết định → lý do → phạm vi → nơi áp dụng → việc còn mở. Khi đổi một nhánh, chỉ xem lại quyết định phụ thuộc.
- Tra cả thiết kế, mã đang chạy, cấu hình, test, issue và PR. Ghi riêng: đã đề xuất / đã có mã / đã chạy thử / đang vận hành. Có thư mục sandbox không chứng minh đã có môi trường xuyên hệ thống.
- Với từng năng lực ghi: tái sử dụng gì, thiếu gì, repo nào sở hữu dữ liệu, ai gọi, chính sách khi lỗi. Sửa mâu thuẫn tại nguồn; không dựng thêm dịch vụ chỉ vì tên mới. Tách phần cần để giao sản phẩm đầu tiên khỏi hướng mở rộng.

## Khi nguồn chuẩn chỉ có tại máy người thiết kế

Người thiết kế chịu trách nhiệm chuyển hành vi sang hợp đồng độc lập. Không chuyển việc xin quyền đọc nguồn cho coder. Chỉ đưa phần được phép chia sẻ; dùng dữ liệu tổng hợp, không phát tán mã riêng, đường dẫn máy, khóa hoặc bản ghi thật.

1. Ghim phiên bản, phụ thuộc và cấu hình có ảnh hưởng. Lần từ route đang đăng ký qua validation, xử lý, lưu trữ và lời gọi ngoài. Loại mã bị comment, stub và hằng số không được gọi.
2. Bảng theo thao tác: đường dẫn/phương thức, quyền và phạm vi tổ chức, header, cấu trúc lồng, kiểu, hoa thường, bắt buộc, mặc định, null hay bỏ khóa, mã HTTP **và** mã nghiệp vụ. Bao gồm bộ lọc, trường sort, phân trang, múi giờ và tiền tệ khi có.
3. Bảng mã theo từng nguồn, trường, chiều và phiên bản. Đối chiếu seed, enum, mapper, phản hồi thực. Nếu mã 5 có hai nghĩa, ghi cả hai, chọn theo bằng chứng của từng luồng; không đổi dữ liệu hàng loạt. Mã lạ giữ raw và chờ đối soát, không suy ra thành công.
4. Mỗi adapter ghi xác thực/làm mới, định danh tương quan, payload, trạng thái hỗ trợ và lỗi từng dòng. Ví dụ gửi A,B, nhận B lỗi trước A thành công: ghép theo ID, chỉ ghi A một lần. Timeout sau gửi là chưa rõ, tra cứu trước khi gửi lại. Không suy ra API tải bản gốc từ API hiển thị.
5. Cung cấp fixture vào → ra → hiệu ứng DB, số lần gọi, sự kiện và khoản thu. Có ca thành công, lỗi, lặp và sai tenant. Ghi nguồn kỳ vọng: đọc tĩnh, mock, chạy baseline, sandbox đối tác hoặc thực tế; không nâng cấp mức bằng chứng. Ví dụ 30 route cùng trả lỗi thiếu ID chỉ chứng minh validation, chưa chứng minh 30 đường thành công.
6. Chạy phần an toàn khả thi tại chỗ. Ghi revision, lệnh tái lập, phạm vi, đạt/sai kỳ vọng/lỗi chạy/bỏ qua. Phân biệt lỗi test, lỗi cũ, thay đổi có chủ đích và hồi quy. Thiếu chứng cứ nào thì nêu người bổ sung và điều kiện cần trước khi mở thật, không chặn phần độc lập.

## Cấu hình, thương mại và sandbox

- Tách năng lực sản phẩm, phiên bản quyền lợi, bảng giá và chính sách. Giá, quota, chiết khấu, hạn dùng và ngưỡng là dữ liệu có hiệu lực, quyền duyệt và audit. Khóa phiên bản lúc chấp nhận báo giá. Không sửa hồi tố; thử thay giá mà không deploy. Phân biệt thiếu giá, giá 0 và miễn phí có điều kiện. Fixture không được kích hoạt thanh toán thật.
- Kiểm tra trùng phí khi dùng chung tài nguyên. Giữ chỗ trước, quyết toán một lần theo khóa nghiệp vụ, giữ trạng thái chưa rõ để đối soát. Tách chi phí thực khỏi khoản được phép thu. Kiểm tra nâng/hạ gói, hết hạn, hoàn và quyền đọc dữ liệu cũ.
- Phân biệt hiển thị, thử, mua, chạy thật và từng kết nối. Chỉ bán quyền lợi có thể cung cấp. Dùng cùng logic tính giá trong mô phỏng; tách tài khoản, dữ liệu, hàng đợi, sổ tiền, credential và đường ra. Thử chứng minh không thu tiền, không gửi thật. Không gộp ranh giới bảo mật chỉ vì dùng chung sandbox.
- Với mô phỏng ghi giả định, phiên bản giá vốn, tải thấp/điển hình/hết hạn mức, lưu trữ tích lũy và chiết khấu. Mục tiêu biên lợi nhuận không phải chi phí đã đo.

## Nghiên cứu và sản phẩm dữ liệu

- Đề cương để hậu kiểm: câu hỏi, phạm vi, cách đo, tiêu chí tối thiểu, phần mở rộng. Không hứa trước kết quả hay khóa cứng bộ dữ liệu khi mục tiêu là so sánh nhiều nguồn. Duy trì bảng phản biện → thay đổi → cách kiểm tra.
- Ghi provenance, quyền sử dụng và giới hạn từng nguồn. Loại một bệnh viện không có nghĩa loại từ điển công khai cùng quốc gia. Không đưa dữ liệu nhạy cảm vào tài liệu công khai.
- Theo dõi từ đề xuất → thu nhận/chuẩn hóa và phiên bản dữ liệu → chia tập chống rò rỉ → baseline → ngân sách huấn luyện → đánh giá → đăng ký/upload model → triển khai có rollback. Với thiết bị biên đo chất lượng, độ trễ, bộ nhớ trên thiết bị đích. Lưu cả kết quả âm và lệnh tái lập.
- Tách bài khoa học có bằng chứng và nguồn trích dẫn khỏi bài giới thiệu dễ hiểu; giữ định dạng đầu ra được yêu cầu, ví dụ LaTeX. Quyền nghiên cứu không tự cấp quyền phát hành model hay bán dịch vụ.

## Kiểm tra trước khi giao

Đọc như coder chỉ mở link trong issue. Có thể viết test đầu tiên mà không hỏi lại người dùng không?

Mẫu một dòng: yêu cầu → tài liệu/phiên bản → repo và issue → phụ thuộc → fixture → tiêu chí đạt → chứng cứ còn thiếu để triển khai thật.

Kiểm luồng chính, retry, quyền, migration và rollback theo rủi ro. Kiểm liên kết, định dạng, lịch sử phiên bản, issue trùng/đã đóng và PR đang làm. Theo luồng xuất bản đã được phép; xác minh lại nhánh và link từ xa. Báo riêng đã viết, đã đẩy, đã mở issue, đã kiểm thử, chưa nghiệm thu. Không dùng số file qua lint làm bằng chứng chức năng.
