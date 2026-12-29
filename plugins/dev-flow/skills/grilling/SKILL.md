---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, every fact looked up, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

## Giữ mạch qua nhiều vòng

- Đọc cả yêu cầu gốc, các đính chính, ảnh và tài liệu bổ sung. Theo ngôn ngữ người dùng. Trước mỗi vòng, cập nhật sổ quyết định theo số câu: đã chốt, thay thế, còn mở, ví dụ chưa duyệt. Giữ số ổn định; chỉ nhắc lại phần thay đổi.
- “Đồng ý tất cả, riêng giá phải cấu hình” chốt phần còn lại, không biến ví dụ thành giá thật. “Đã có sandbox chưa?” là câu hỏi kiểm chứng: tra thiết kế, mã, cấu hình và bằng chứng chạy; giải thích phần dùng lại và phần thiếu. Không coi câu hỏi là bác bỏ hay phê duyệt cả vòng. Nếu chỉ trả lời một câu, giữ các câu khác còn mở.
- Tách quyết định sản phẩm khỏi chi tiết có thể tự tra. Đề xuất có đánh đổi, ví dụ biên và phương án tối thiểu; không hỏi lại để xác nhận điều đã được chốt. Khi thiếu công cụ ủy quyền, tự tra. Đừng biến cuộc phỏng vấn thành danh sách dài tính năng ngoài mục tiêu.
- Khi bàn giao, chuyển sổ quyết định, bằng chứng, điều không làm, thứ tự phụ thuộc và điều kiện mở thật. Phân biệt đồng ý phương án với yêu cầu sửa repo hay mở issue. Nếu đã được giao thực hiện thì tiếp tục trong phạm vi đó.

## Sau khi chốt: tài liệu thiết kế trước, issue sau

Người dùng xác nhận đã hiểu nhau rồi nhờ mở issue thì xem repo có khai luồng tài liệu thiết kế không: `CONVENTIONS.md`
có mục `## Tài liệu thiết kế`, hoặc `AGENTS.md` (`CLAUDE.md`) chỉ một skill thiết kế cho bước mở issue.

- **Có khai:** đừng mở issue tay. Gọi skill thiết kế mà `AGENTS.md` chỉ, đưa kèm mọi quyết định đã chốt trong buổi grill
  (mục tiêu, phạm vi trong và ngoài, quyết định kèm lý do, điều kiện xong, rủi ro). Skill đó chỉ hỏi phần còn thiếu, rồi
  lo việc đưa tài liệu vào repo thiết kế; issue sinh từ tài liệu và có link tới nó. `AGENTS.md` không chỉ skill nào thì
  hỏi người dùng một câu trước khi làm.
- **Không khai:** mở issue như thường, ghi các quyết định đã chốt vào thân issue.

Mỗi tính năng một tài liệu, một luồng riêng; buổi grill chạm nhiều repo thì mỗi repo đi trọn luồng của nó.
