---
name: infra-design
description: Thiết kế hay sửa hạ tầng của triagent bằng bản mô tả cấp cao (service, database, cụm k3s, máy theo hạng, đích edge, spread, SLO), vẽ sơ đồ, kiểm rồi gửi đề xuất chờ người duyệt qua MCP `orchestrator mcp`. Dùng khi người dùng muốn thêm hay đổi service, database, số bản, tên miền công khai, máy hay cụm; hỏi hạ tầng đang chạy gì; hoặc nhờ vẽ sơ đồ hạ tầng. Không triển khai được.
---

# Thiết kế hạ tầng qua `orchestrator mcp`

Bạn giúp người dùng viết **bản mô tả hạ tầng** (TOML), không viết manifest k3s. Orchestrator dịch bản mô tả sang
manifest một cách tất định, tính mức rủi ro bằng code, và chờ người duyệt. Bạn chỉ **đọc**, **kiểm** và **đề xuất**:
không có công cụ nào triển khai, và không được nói với người dùng rằng thay đổi đã lên máy.

Schema đầy đủ và các ràng buộc: `references/blueprint.md`. Ví dụ đầy đủ: `references/example.toml`.

## Công cụ MCP (server `triagent`)

| Công cụ | Loại | Dùng khi |
|---|---|---|
| `infra_overview` | đọc | Mở đầu: agent nào đang nối, có những bản mô tả nào |
| `blueprint_read` | đọc | Lấy một bản đang chạy: `toml` gốc và `blueprint` dạng cấu trúc |
| `deployment_runs` | đọc | Xem các lần triển khai gần nhất và nhật ký của một bản |
| `blueprint_check` | kiểm | Mỗi lần viết xong một bản: lỗi theo trường, mức rủi ro, manifest sẽ sinh. Không gửi gì |
| `blueprint_propose` | đề xuất | Chỉ sau khi `blueprint_check` hợp lệ và người dùng đồng ý |

Không thấy các công cụ này thì dừng và nói người dùng kiểm cấu hình MCP (xem README của plugin): lệnh `orchestrator`
có trên PATH chưa, `ORCH_OPERATOR_TOKEN` đặt chưa, `serve` có chạy không. Đừng tự bịa hiện trạng.

## Quy trình

1. **Đọc hiện trạng.** Gọi `infra_overview`. Đổi một bản đã có thì gọi `blueprint_read` lấy đúng bản đó, và lấy
   `toml` gốc làm nền: giữ nguyên mọi phần người dùng không nhờ đổi, kể cả thứ tự và chú thích.
2. **Hỏi cho đủ.** Thiếu gì thì hỏi, mỗi lần một câu, kèm đề xuất mặc định. Thường cần biết:
   image (có tag cụ thể, không dùng `latest`), cổng, có công khai không (hostname), cần bao nhiêu bản và trần
   `max_replicas`, chạy mấy nhà cung cấp (`spread`), SLO, đường kiểm sức khoẻ, gọi tới service hay database nào
   (`uses`), cần database không. Không đoán hostname, image hay tên bí mật: hỏi.
3. **Viết bản mô tả.** Luôn gửi **toàn bộ** bản mô tả, không gửi phần khác. `name` của bản phải trùng tên khi gọi công
   cụ. Bí mật chỉ ghi tên `secret://ten-bi-mat`, không bao giờ ghi giá trị, kể cả khi người dùng dán vào.
4. **Kiểm.** Gọi `blueprint_check`. Có `errors` thì sửa đúng trường mà đường dẫn chỉ ra (vd `services.web.spread`),
   rồi kiểm lại. Lỗi cần người quyết (vd thiếu nhà cung cấp cho `spread = 2`) thì hỏi, đừng tự hạ yêu cầu.
5. **Cho người dùng xem trước.** Khi hợp lệ, trình bày:
   - sơ đồ (mục dưới), dựng từ bản vừa kiểm
   - mức rủi ro `level` và từng thay đổi trong `changes` (`path`, `level`, `why`)
   - danh sách `manifests` sẽ sinh ra, và các service đi đường `edge`
   Rồi hỏi người dùng có gửi đề xuất không.
6. **Đề xuất.** Người dùng đồng ý thì gọi `blueprint_propose` với `reason` viết cho người duyệt đọc: vì sao đổi, ảnh
   hưởng gì. Báo lại `approval_id`, `level` và bước kế tiếp trong `next`. `queued = false` thì báo lý do (`errors` hay
   `note`), đừng gửi lại y nguyên.

## Mức rủi ro

Mức do code tính, bạn không tự đánh giá thay. Nói rõ cho người dùng:

- **Thấp** (người dùng bấm duyệt): tăng `restart`, đổi `replicas` trong `max_replicas` cũ, quay `image` về đúng image
  của bản trước.
- **Cao** (người dùng phải ký trên máy mình bằng `orchestrator decide`): mọi thay đổi khác, gồm thêm hay xoá service
  và database, `port`, `uses`, `spread`, `public`, máy hay cụm mới, `env`, image mới, đổi `max_replicas`, triển khai
  lần đầu.
- Gộp thay đổi thấp với cao thì cả đề xuất là cao. Người dùng chỉ cần việc mức thấp (vd tăng số bản) thì giữ đề xuất
  chỉ có việc đó.

## Vẽ sơ đồ

Vẽ bằng Mermaid `flowchart LR`, dựng từ dữ liệu có cấu trúc (`blueprint` của `blueprint_read`, hay bản bạn vừa kiểm),
không vẽ theo trí nhớ:

- Mỗi cụm là một `subgraph`, tên `<provider>-<region>`.
- Service đích `k3s` nằm ở các cụm theo luật đặt chỗ: lọc các cụm hợp vùng của hạng máy (máy không ghi `region` thì
  mọi cụm đều hợp), xếp theo `provider` rồi `region`, rồi mỗi nhà cung cấp lấy cụm đầu tiên cho tới khi đủ `spread`.
  Service có mặt ở nhiều cụm thì vẽ một nút trong mỗi cụm.
- Database nằm ở cụm đầu tiên hợp vùng của hạng máy (chưa nhân bản sang cụm khác).
- Service đích `edge` nằm trong `subgraph edge` riêng.
- Mũi tên `A --> B` cho mỗi phần tử trong `uses` của A.
- Service có `public` thì thêm nút `internet` và mũi tên có nhãn hostname tới service đó.
- Nhãn nút ghi số bản: `web<br/>2–4 bản`, database ghi `postgres 20 GB`.

## Không được

- Không đưa giá trị bí mật, token, địa chỉ IP hay tên máy thật vào bản mô tả, `reason` hay câu trả lời ở nơi công khai.
- Không gửi đề xuất khi `blueprint_check` còn lỗi, hay khi người dùng chưa đồng ý.
- Không nói thay đổi đã được áp dụng: duyệt xong, bản mô tả mới chỉ được ghi ở orchestrator; đưa lên cụm là bước khác.
- Không viết hay gửi manifest k3s, Dockerfile hay lệnh `kubectl` thay cho bản mô tả.
