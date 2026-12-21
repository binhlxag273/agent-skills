# dev-flow

Skill cho vòng phát triển phần mềm, chạy bằng Claude Code. Trước đây nằm trong `.claude/skills/` của triagent.

| Skill | Dùng khi | Gọi |
|---|---|---|
| `grilling` | Ý tưởng hay kế hoạch còn mơ hồ: hỏi theo vòng tới khi hai bên hiểu như nhau | tự nhận, hoặc `/grill-me` |
| `grill-me` | Lối tắt gọi `grilling` | `/dev-flow:grill-me` |
| `role-review` | Có nên làm không, thiết kế có đúng không, tin được tới đâu: chấm PR hay issue theo vai product, architect, reliability rồi tới code | tự nhận, hoặc `/dev-flow:role-review #12` |
| `code-review` | Chỉ cần tìm lỗi trong diff: mỗi lỗi có `file:dòng`, cách làm nó xảy ra và mức bằng chứng | tự nhận, hoặc `/dev-flow:code-review #12` |
| `issue-status` | Bắt đầu làm một issue: chuyển nó sang In Progress trước khi sửa code, rồi In Review khi mở PR, Blocked khi vướng | tự nhận, hoặc `/dev-flow:issue-status #12` |

Các skill chỉ đọc và báo cáo: không sửa code, không bình luận lên GitHub, không merge nếu không được nhờ đúng việc đó.
Ngoại lệ là `issue-status`: nó ghi nhãn trạng thái và một bình luận nhận việc lên đúng issue mình đang làm.

Repo khai luồng tài liệu thiết kế (`CONVENTIONS.md` có mục `## Tài liệu thiết kế`, hoặc `AGENTS.md` chỉ một skill thiết
kế) thì grill xong `grilling` chuyển sang skill thiết kế đó thay vì mở issue tay, và hai skill review đối chiếu diff với
tài liệu (dòng `Design:` của PR hay link trong issue): phạm vi, quyết định đã chốt, điều kiện xong. Repo không khai thì
giữ như cũ.

## Cài

```bash
claude plugin marketplace add binhlxag273/agent-skills
claude plugin install dev-flow@binhlxag273-skills
```

## Giấy phép

MIT. `grilling` và `grill-me` lấy từ [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, giữ nguyên
`LICENSE` trong thư mục của chúng). `role-review`, `code-review` và `issue-status` tự viết. `role-review` lấy ý từ mattpocock/skills,
garrytan/gstack, addyosmani/agent-skills (đều MIT) và Google eng-practices, không chép nguyên văn.
