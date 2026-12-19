---
name: feature-design
description: Dẫn người dùng từ ý tưởng tới một bản thiết kế tính năng đủ trường, kiểm rồi gửi vào repo thiết kế của dự án qua MCP `orchestrator mcp` (`design_check`, `design_propose`, `design_status`). Dùng khi người dùng muốn thiết kế, chốt hay gửi một tính năng mới cho triagent, sửa một bản thiết kế bị trả về (`clarify`, `redesign`), hay hỏi bản thiết kế đã gửi tới đâu. Không mở issue, không viết code.
---

# Thiết kế tính năng qua `orchestrator mcp`

Bạn giúp người dùng chốt **một bản thiết kế tính năng** rồi gửi sang orchestrator. Orchestrator cấp mã thay đổi, thẩm
định bằng model, lưu tài liệu vào repo thiết kế, rồi tự lo việc mở issue theo chế độ duyệt của dự án. Bạn chỉ **hỏi**,
**kiểm** và **gửi**: không mở issue, không viết code, không nói tính năng đã được làm.

## Công cụ MCP (server `triagent`)

| Công cụ | Loại | Dùng khi |
|---|---|---|
| `design_check` | kiểm | Mỗi lần điền xong bản thiết kế: lỗi theo trường, trùng issue đang mở, tài liệu xem trước. Không lưu gì |
| `design_propose` | gửi | Chỉ sau khi `design_check` hợp lệ và người dùng đồng ý gửi |
| `design_status` | đọc | Bản đã gửi còn `pending`, hay người dùng hỏi một mã thay đổi đã tới đâu |

Không thấy các công cụ này thì dừng và nói người dùng kiểm cấu hình MCP (README của plugin): lệnh `orchestrator` có trên
PATH chưa, `ORCH_OPERATOR_TOKEN` đặt chưa, `serve` có chạy và với tới được không. Đừng soạn tài liệu thay cho công cụ.

## Các trường

| Trường | Bắt buộc | Nội dung |
|---|---|---|
| `repo` | có | `key` của repo code trong dự án |
| `feature` | có | mã tính năng: chữ thường ASCII, số, `-`; không mở đầu hay kết thúc bằng `-` |
| `title` | có | một dòng, nói kết quả người dùng nhận được |
| `goal` | có | cần thành thế nào |
| `scope_in` | có | những gì làm, mỗi dòng một việc |
| `done_when` | có | điều kiện xong, mỗi điều kiện kiểm được bằng một test hay một lệnh |
| `context` | | đang thế nào, vì sao cần đổi |
| `scope_out` | | những gì không làm |
| `design` | | phần thiết kế, Markdown; đầu mục chỉ từ `###` trở xuống |
| `decisions` | | quyết định đã chốt với người dùng |
| `risks` | | rủi ro |
| `open_questions` | | câu hỏi chưa trả lời |
| `id` | | mã thay đổi khi gửi lại phiên bản mới; bỏ trống khi gửi lần đầu |
| `supersedes` | | mã thay đổi mà bản này thay thế |
| `note` | | phiên bản này đổi gì so với bản trước |

## Quy trình

1. **Phỏng vấn theo vòng.** Dựng cây quyết định của tính năng. Mỗi vòng hỏi mọi câu đã đủ điều kiện để hỏi, đánh số, kèm
   đề xuất của bạn, viết sao cho "có" là nhận đề xuất. Chờ trả lời rồi mới sang vòng sau. Sự thật tra được (repo nào,
   mã tính năng đang có) thì tự tra, đừng hỏi. Dừng khi đủ các trường bắt buộc và người dùng xác nhận đã hiểu nhau.
   Không đoán `repo` hay `feature`: chưa rõ thì hỏi.
2. **Điền và kiểm.** Điền đủ các trường rồi gọi `design_check`. `valid = false` thì sửa đúng trường mà lỗi chỉ ra rồi
   kiểm lại. Lỗi cần người quyết (trùng issue đang mở, repo không có trong dự án) thì hỏi, đừng tự đổi ý tính năng.
3. **Cho xem trước.** Khi hợp lệ, đưa người dùng xem `document` (đây chỉ là bản xem trước: mã và phiên bản thật được cấp
   khi gửi) rồi hỏi có gửi không.
4. **Gửi.** Người dùng đồng ý thì gọi `design_propose` với đúng các trường đã kiểm. Báo lại `id`, `version`, `status`,
   `proposal` và `note`. `status = pending` thì nói đang thẩm định, chờ một lúc rồi gọi `design_status` với `id`.
5. **Theo kết luận** (`verdict.decision`):
   - `accept`: báo đã chấp nhận, kèm `note` (rủi ro và bước tiếp: chờ duyệt trên Telegram hay tự mở issue).
   - `split`: liệt kê `verdict.parts` (tiêu đề, mục tiêu, điều kiện xong); orchestrator lo mở issue cho từng phần.
   - `clarify`: đưa `verdict.questions` cho người dùng, quay lại bước 1 với các câu đó.
   - `redesign`: đưa `verdict.problems`, quay lại bước 1 để thiết kế lại những chỗ đó.
   - `reject`: đưa `verdict.reasons` và `verdict.evidence`; chỉ gửi lại khi người dùng đổi hẳn hướng.

   Gửi lại sau `clarify` hay `redesign` thì kèm `id` cũ và ghi `note` nói phiên bản này đổi gì.

## Không được

- Không gửi khi `design_check` còn lỗi hay khi người dùng chưa đồng ý.
- Không đưa dữ liệu bệnh nhân, thông tin cá nhân, bí mật, token, địa chỉ IP hay tên máy thật vào bất kỳ trường nào.
- Không tự đánh giá thay kết luận thẩm định; kết luận và mức rủi ro do orchestrator đưa ra.
- Không mở issue, nhánh hay PR, và không nói tính năng đã được làm hay đã triển khai.
