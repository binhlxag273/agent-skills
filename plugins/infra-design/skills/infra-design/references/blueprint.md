# Schema bản mô tả hạ tầng

Theo crate `triagent-blueprint` của triagent. Trường lạ bị từ chối. `blueprint_check` báo mọi lỗi một lần, mỗi lỗi kèm
đường dẫn tới đúng trường.

Tên (bản mô tả, hạng máy, service, database, provider, region, tên bí mật): chữ thường, số, `-`, không bắt đầu hay kết
thúc bằng `-`, tối đa 40 ký tự.

## Gốc

| Trường | Kiểu | Ghi chú |
|---|---|---|
| `name` | tên | Tên ứng dụng, thành namespace trong cụm. Trùng tên truyền vào công cụ |
| `[[clusters]]` | danh sách | Mỗi phần tử một cụm k3s: một nhà cung cấp, một vùng |
| `[machines.<hạng>]` | bảng | Máy theo hạng, không theo tên máy thật |
| `[services.<tên>]` | bảng | |
| `[databases.<tên>]` | bảng | Tên database không trùng tên service |

## `[[clusters]]`

| Trường | Bắt buộc | Ghi chú |
|---|---|---|
| `provider` | có | Tên module nhà cung cấp, vd `hetzner`, `self` |
| `region` | có | Vd `fsn1`. Mỗi cặp `provider`, `region` chỉ khai một lần |

## `[machines.<hạng>]`

| Trường | Bắt buộc | Mặc định | Ghi chú |
|---|---|---|---|
| `cpu` | có | | Trên 0, tới 256 |
| `ram_gb` | có | | Trên 0, tới 2048 |
| `region` | không | mọi vùng | Phải có ít nhất một cụm ở vùng này |
| `role` | không | `app` | `app`, `db` hoặc `edge` |

## `[services.<tên>]`

| Trường | Bắt buộc | Mặc định | Ghi chú |
|---|---|---|---|
| `image` | có | | Có tag cụ thể, không khoảng trắng |
| `port` | có | | 1 tới 65535 |
| `machine` | có | | Hạng máy trong `machines`, không phải `role = "db"`. Đích `edge` cần `role = "edge"` và ngược lại |
| `target` | không | `k3s` | `k3s` hoặc `edge` (máy biên, đường Docker cũ, không sinh manifest) |
| `replicas` | không | 1 | 1 tới `max_replicas` |
| `max_replicas` | không | 1 | 1 tới 50. Trần đã duyệt; lớn hơn `replicas` thì có HPA tự giãn |
| `public` | không | nội bộ | Hostname đầy đủ, vd `app.example.com` |
| `spread` | không | 1 | Số nhà cung cấp khác nhau phải chạy service. Đích `edge` phải là 1 |
| `slo` | không | | `{ availability = 99.5, p95_ms = 300 }`; `availability` trên 0 và dưới 100 |
| `health_path` | không | | Bắt đầu bằng `/` |
| `env` | không | | Tên biến chữ hoa, số, `_`. Giá trị bí mật ghi `secret://ten` |
| `uses` | không | | Tên service hay database mà service này gọi tới, không gồm chính nó |
| `restart` | không | 0 | Tăng lên một để khởi động lại mọi bản (mức thấp) |

`spread = N` cần ít nhất N nhà cung cấp khác nhau trong các cụm hợp vùng của hạng máy.

## `[databases.<tên>]`

| Trường | Bắt buộc | Mặc định | Ghi chú |
|---|---|---|---|
| `engine` | không | `postgres` | Hiện chỉ có `postgres` |
| `size_gb` | có | | 1 tới 10000 |
| `machine` | có | | Hạng máy `role = "db"`, có cụm hợp vùng |
| `password` | có | | Chỉ tên bí mật: `secret://ten-bi-mat` |

## Kết quả của `blueprint_check`

```json
{ "valid": false, "errors": ["services.web.port: từ 1 tới 65535"] }
```

```json
{
  "valid": true,
  "level": "high",
  "changes": [{ "path": "services.api", "level": "high", "why": "thêm service" }],
  "manifests": ["hetzner-fsn1/shop/deployment-api.yaml"],
  "edge": []
}
```

## Kết quả của `blueprint_propose`

```json
{ "queued": true, "approval_id": "…", "level": "low", "changes": ["…"], "next": "người dùng bấm duyệt" }
```

`queued = false` kèm `errors` (bản mô tả sai) hoặc `note` (không khác bản đang chạy).
