# infra-design

Plugin giúp AI desktop thiết kế hạ tầng và thiết kế tính năng của triagent:

- skill `infra-design` dạy viết bản mô tả hạ tầng cấp cao: service, database, công khai, trần số bản, SLO, máy theo
  hạng, đích k3s hoặc edge, spread
- skill `feature-design` dẫn người dùng tới một bản thiết kế tính năng đủ trường, kiểm rồi gửi vào repo thiết kế của dự
  án; orchestrator thẩm định và lo việc mở issue. Không có MCP (phiên cloud, claude.ai trên web) thì skill soạn bản nháp
  và mở PR nháp (nhánh `draft/`) trên repo thiết kế; orchestrator dò PR nháp và đi tiếp như đường MCP
- cấu hình MCP trỏ tới lệnh cục bộ `orchestrator mcp`, để đọc hiện trạng, kiểm và gửi đề xuất

AI chỉ đề xuất. Không có công cụ triển khai hay mở issue: đề xuất hạ tầng vào hàng chờ duyệt của orchestrator, người
dùng duyệt (mức thấp) hoặc ký trên máy mình (mức cao); bản thiết kế được thẩm định rồi mở issue theo chế độ duyệt của
dự án. Dữ liệu thật chỉ đi qua MCP có token, không nằm trong repo này.

## Cần có

- Lệnh `orchestrator` của triagent, có lệnh con `mcp`, trên PATH (hoặc đặt đường dẫn ở `TRIAGENT_ORCHESTRATOR`).
- `orchestrator serve` đang chạy và với tới được, mặc định `http://127.0.0.1:50061` (đổi bằng `TRIAGENT_OPERATOR_URL`).
- Biến môi trường `ORCH_OPERATOR_TOKEN`: token vận hành của `serve`. Đặt ở môi trường của ứng dụng, không ghi vào repo.

### Nối từ máy khác qua VPN

`serve` mặc định chỉ nghe ở `127.0.0.1`, và cổng này là gRPC không mã hoá. Muốn chat từ một máy khác (laptop) thì nối
hai máy bằng một VPN như Tailscale hay WireGuard:

1. Trên máy chạy `serve`: `orchestrator serve --addr <địa chỉ của máy trong VPN>:50061`. Cổng này cũng là kênh của
   agent hệ thống, nên chỉ đặt ở địa chỉ trong VPN.
2. Trên máy chat: đặt `TRIAGENT_OPERATOR_URL=http://<địa chỉ đó>:50061` cùng `ORCH_OPERATOR_TOKEN`.

Không mở cổng này ra Internet hay qua tunnel công khai: token đi dạng rõ, chỉ VPN giữ nó kín. Chưa hỗ trợ ứng dụng chỉ
nối MCP qua HTTPS (claude.ai trên web, điện thoại).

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
file zip của từng thư mục `skills/infra-design` và `skills/feature-design`.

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

Nhờ AI kiểu "thiết kế tính năng đăng nhập bằng Google cho repo `web`". Skill hỏi theo vòng cho tới khi đủ trường, gọi
`design_check`, cho bạn xem tài liệu, rồi hỏi trước khi gọi `design_propose`. Kết luận `clarify` hay `redesign` thì hỏi
tiếp và gửi lại thành phiên bản mới.

## Cấu trúc

| Đường dẫn | Là gì |
|---|---|
| `.claude-plugin/plugin.json` | Khai plugin |
| `.mcp.json` | MCP server `triagent` trỏ tới `orchestrator mcp` |
| `skills/infra-design/SKILL.md` | Quy trình, mức rủi ro, cách vẽ sơ đồ |
| `skills/infra-design/references/` | Schema bản mô tả và ví dụ |
| `skills/feature-design/SKILL.md` | Phỏng vấn, các trường của bản thiết kế, xử lý kết luận thẩm định |

Schema theo crate `triagent-blueprint` của triagent; đổi schema bên đó thì sửa `references/blueprint.md` theo. Các
trường của bản thiết kế theo công cụ `design_check` của `orchestrator mcp`; đổi bên đó thì sửa `feature-design` theo.

Bản mô tả thật, manifest đã dịch và cấu hình OpenTofu nằm ở repo hạ tầng riêng tư, không ở đây.
