# infra-design

Plugin giúp AI desktop thiết kế hạ tầng của triagent:

- skill dạy viết bản mô tả hạ tầng cấp cao: service, database, công khai, trần số bản, SLO, máy theo hạng, đích k3s
  hoặc edge, spread
- cấu hình MCP trỏ tới lệnh cục bộ `orchestrator mcp`, để đọc hiện trạng, kiểm bản mô tả và gửi đề xuất

AI chỉ đề xuất. Không có công cụ triển khai: đề xuất vào hàng chờ duyệt của orchestrator, người dùng duyệt (mức thấp)
hoặc ký trên máy mình (mức cao). Dữ liệu thật chỉ đi qua MCP có token, không nằm trong repo này.

## Cần có

- Lệnh `orchestrator` của triagent, có lệnh con `mcp`, trên PATH (hoặc đặt đường dẫn ở `TRIAGENT_ORCHESTRATOR`).
- `orchestrator serve` đang chạy và với tới được, mặc định `http://127.0.0.1:50061` (đổi bằng `TRIAGENT_OPERATOR_URL`).
- Biến môi trường `ORCH_OPERATOR_TOKEN`: token vận hành của `serve`. Đặt ở môi trường của ứng dụng, không ghi vào repo.

## Cài

Claude Code, hoặc ứng dụng desktop có Claude Code:

```bash
claude plugin marketplace add binhlxag273/agent-skills
claude plugin install infra-design@binhlxag273-skills
```

Repo muốn đề nghị cài sẵn thì khai trong `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "binhlxag273-skills": { "source": { "source": "github", "repo": "binhlxag273/agent-skills" } }
  },
  "enabledPlugins": { "infra-design@binhlxag273-skills": true }
}
```

Ứng dụng chat Claude Desktop (không có plugin): thêm MCP server vào `claude_desktop_config.json`, và tải skill lên bằng
một file zip của thư mục `skills/infra-design`.

```json
{
  "mcpServers": {
    "triagent": {
      "command": "/đường/dẫn/tới/orchestrator",
      "args": ["mcp", "--url", "http://127.0.0.1:50061"],
      "env": { "ORCH_OPERATOR_TOKEN": "<token vận hành của serve>" }
    }
  }
}
```

## Dùng

Nhờ AI kiểu "thêm service `api` công khai ở `api.example.com`, chạy hai nhà cung cấp", hay "vẽ sơ đồ hạ tầng đang
chạy". Skill đọc hiện trạng, hỏi phần còn thiếu, viết bản mô tả, gọi `blueprint_check`, vẽ sơ đồ, rồi hỏi bạn trước khi
gọi `blueprint_propose`.

## Cấu trúc

| Đường dẫn | Là gì |
|---|---|
| `.claude-plugin/plugin.json` | Khai plugin |
| `.mcp.json` | MCP server `triagent` trỏ tới `orchestrator mcp` |
| `skills/infra-design/SKILL.md` | Quy trình, mức rủi ro, cách vẽ sơ đồ |
| `skills/infra-design/references/` | Schema bản mô tả và ví dụ |

Schema theo crate `triagent-blueprint` của triagent; đổi schema bên đó thì sửa `references/blueprint.md` theo.

Bản mô tả thật, manifest đã dịch và cấu hình OpenTofu nằm ở repo hạ tầng riêng tư, không ở đây.
