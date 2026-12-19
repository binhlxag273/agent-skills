# agent-skills

Marketplace plugin định dạng Claude Code: skill và plugin dùng chung cho các repo của binhlxag273. Repo công khai, nên
không chứa địa chỉ máy, tên dịch vụ thật hay bí mật (CI kiểm).

| Plugin | Làm gì |
|---|---|
| [`infra-design`](plugins/infra-design) | AI desktop thiết kế hạ tầng và thiết kế tính năng của triagent qua `orchestrator mcp`: đọc, kiểm, đề xuất; không triển khai |
| [`dev-flow`](plugins/dev-flow) | Vòng phát triển theo vai: phỏng vấn yêu cầu (`grilling`), review theo vai (`role-review`), tìm lỗi trong code (`code-review`) |
| [`pstack`](https://github.com/michael-denyer/pstack-claude) | Bên ngoài, MIT. `poteto-mode` và các playbook, nguyên tắc viết code, review nhiều agent. Marketplace chỉ trỏ tới repo gốc nên luôn lấy bản mới nhất |

```bash
claude plugin marketplace add binhlxag273/agent-skills
claude plugin install <plugin>@binhlxag273-skills
```

Tên marketplace là `binhlxag273-skills`, khác tên repo: Claude Code giữ tên `agent-skills` cho marketplace chính thức của
Anthropic và từ chối cài marketplace nào khác mang tên đó.

## Thêm plugin

Mỗi plugin một thư mục `plugins/<tên>/` có `.claude-plugin/plugin.json`, `README.md` và `LICENSE` riêng, rồi khai trong
`.claude-plugin/marketplace.json`. Skill lấy từ nơi khác thì giữ nguyên file giấy phép gốc của nó.

## Kiểm

```bash
python3 -m unittest discover -s scripts
FORBIDDEN_TERMS="$(cat ~/.config/agent-skills/forbidden.txt)" python3 scripts/check_public.py
claude plugin validate --strict .
for p in plugins/*/; do claude plugin validate --strict "$p"; done
```

CI chạy các bước này. `scripts/check_public.py` chặn bí mật, địa chỉ IP thật, tên miền ngoài danh sách cho phép, và
từ cấm lấy từ secret `FORBIDDEN_TERMS` (Settings → Secrets → Actions, mỗi dòng một tên dịch vụ hay tên máy thật), để
chính danh sách đó không lộ ra. Thiếu secret thì CI vẫn chạy nhưng không kiểm tên thật.
