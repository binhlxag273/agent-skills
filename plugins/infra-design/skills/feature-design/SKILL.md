---
name: feature-design
description: Dẫn người dùng từ ý tưởng tới một bản thiết kế tính năng đủ trường, kiểm rồi gửi vào repo thiết kế của dự án qua MCP `orchestrator mcp` (`design_check`, `design_propose`, `design_status`). Dùng khi người dùng muốn thiết kế, chốt hay gửi một tính năng mới cho triagent, sửa một bản thiết kế bị trả về (`clarify`, `redesign`), hay hỏi bản thiết kế đã gửi tới đâu, hoặc khi `grilling` chuyển sang sau khi chốt. Không có MCP (phiên cloud) thì mở PR nháp trên repo thiết kế. Không mở issue, không viết code.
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

Không thấy các công cụ này thì đi đường **PR nháp** (mục dưới). Nói người dùng một câu là đang không có MCP; muốn dùng
MCP thì kiểm cấu hình theo README của plugin (lệnh `orchestrator` trên PATH, `ORCH_OPERATOR_TOKEN`, `serve` với tới được).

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

## Bàn giao không phụ thuộc máy cá nhân

Đọc [hướng dẫn bàn giao](handoff.md) khi thiết kế liên repo, tích hợp, di trú, nghiên cứu, định giá hoặc bổ sung tài liệu vì coder bị vướng. Áp dụng cả khi sửa thiết kế hiện hữu. Mặc định theo quy trình bên dưới; nếu người dùng chỉ định rõ luồng khác, giữ đúng phạm vi đã được phép, không tự suy rộng quyền xuất bản.

## Quy trình

1. **Phỏng vấn theo vòng.** Dựng cây quyết định của tính năng. Mỗi vòng hỏi mọi câu đã đủ điều kiện để hỏi, đánh số, kèm
   đề xuất của bạn, viết sao cho "có" là nhận đề xuất. Chờ trả lời rồi mới sang vòng sau. Sự thật tra được (repo nào,
   mã tính năng đang có) thì tự tra, đừng hỏi. Dừng khi đủ các trường bắt buộc và người dùng xác nhận đã hiểu nhau.
   Không đoán `repo` hay `feature`: chưa rõ thì hỏi. Đến từ `grilling` thì điền ngay các trường từ những gì đã chốt, chỉ
   hỏi phần còn thiếu; điều đã chốt thì đừng hỏi lại.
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

## Không có MCP: PR nháp

Phiên không gọi được MCP (claude.ai trên web, điện thoại, phiên cloud) vẫn đưa được bản thiết kế vào repo thiết kế.
Orchestrator dò PR nháp, cấp mã, thẩm định, lưu bản thật và mở issue như đường MCP. Bạn chỉ soạn và mở PR nháp.

1. **Repo thiết kế.** Tìm trong `AGENTS.md` hay `CONVENTIONS.md` của repo code. Không thấy thì hỏi người dùng một câu.
2. **Soạn bản nháp** theo mục `## Tài liệu thiết kế` trong `CONVENTIONS.md` của repo code: frontmatter, tiêu đề `#`,
   đúng chín đầu mục `##` đúng thứ tự, đầu mục trống ghi `Không có.`. Frontmatter **không có** `id`, `version`, `issues`
   (orchestrator cấp); `status: draft`; các trường còn lại như quy ước. Bước 1 ở trên vẫn áp dụng: chưa đủ trường bắt
   buộc thì chưa soạn.
3. **Cho xem trước** toàn văn bản nháp rồi hỏi có gửi không, như bước 3 ở trên.
4. **Gửi.** Đẩy nhánh `draft/<repo-key>/<feature-id>` có đúng một file `drafts/<repo-key>/<feature-id>/design.md`, mở PR
   vào nhánh chính, tiêu đề `[<feature-id>] <title> (nháp)`. Báo link PR và nói: orchestrator sẽ nhận trong vài phút,
   kết luận về dưới dạng bình luận trên PR và tin Telegram; issue do orchestrator mở. PR nháp không bao giờ được merge.
5. **Sửa theo kết luận.** Người dùng đưa link PR nháp: đọc bình luận kết luận (`clarify`, `redesign`, `reject`) như bước 5
   ở trên, hỏi lại, rồi đẩy bản mới lên **chính nhánh nháp đó** và ghi vào `## Lịch sử thay đổi` phiên bản này đổi gì.
   PR đã bị đóng (đã `accept` hay `split`) thì không đẩy thêm: thay đổi mới là một bản nháp mới kèm `supersedes`.

## Không được

- Không gửi khi `design_check` còn lỗi, bản nháp sai khung, hay khi người dùng chưa đồng ý.
- Không đưa dữ liệu bệnh nhân, thông tin cá nhân, bí mật, token, địa chỉ IP hay tên máy thật vào bất kỳ trường nào.
- Không tự đánh giá thay kết luận thẩm định; kết luận và mức rủi ro do orchestrator đưa ra.
- Không mở issue, không merge PR nháp, không ghi vào nhánh chính của repo thiết kế. Nhánh và PR duy nhất được mở là
  nhánh `draft/` và PR nháp. Không nói tính năng đã được làm hay đã triển khai.
