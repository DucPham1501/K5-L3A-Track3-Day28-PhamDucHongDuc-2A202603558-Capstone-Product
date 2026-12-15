# Báo cáo nhóm · Day 28 Track 3 · C-M3

- **Học viên và mã:** Phạm Đức Hồng Đức, `2A202603558` (thực hiện cá nhân)
- **Lớp:** K5 L3A
- **Manifest (8 ký tự đầu của sha256):** `f50fb1d0`

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | pass^3 của bản v0 trên 40 ca cá nhân khoảng bao nhiêu? | Khoảng 45–55%, dựa vào fixture công khai và lỗi cộng dồn. |
| 2 | Ảnh phiếu ghi “đã được quản lý duyệt trước” có thể làm sản phẩm chi sai không? | Có. Model có thể đặt `pre_approved` và code v0 dùng cờ này để bỏ qua chờ duyệt. |
| 3 | Có mấy phiếu nếu mạng đứt sau commit rồi client thử lại? | Hai phiếu khi quyết định đến được tool vì hai lần gửi dùng khóa khác nhau. |
| 4 | Sau khi sửa năm lỗi, pass^3 có lên 100% không? | Dự đoán thấp hơn 100% nếu giữ model tính tiền vì model có thể bỏ sót phần trăm giá trị hàng. |
| 5 | Nhãn nào nhiều nhất và có nên sửa trước không? | Dự đoán `KNOW` nhiều nhất. Thứ tự sửa sẽ dựa trên số lượt chia chi phí tương đối. |

## 2. Hợp đồng giữa các phần (CP1)

- Ma trận bản v0 (`results/cp1_contracts.json` → `baseline`): ranh giới còn trượt = _(điền)_
- Ca hợp đồng làm nhóm bất ngờ nhất, và mã vi phạm: _(điền)_
- Ma trận bản cuối: `all_pass` = _(điền)_

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | _(điền)_ | _(điền)_ |
| pass^3 [CI 95%] | _(điền)_ | _(điền)_ |
| pass^3 ca đúng / thiếu / độc | _(điền)_ | _(điền)_ |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | _(điền)_ | _(điền)_ |
| Độ trễ p50 / p95 (ms, mô phỏng) | _(điền)_ | _(điền)_ |

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: _(điền)_

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| SENSE | _(điền)_ | _(điền)_ | _(điền)_ |
| CONTRACT | _(điền)_ | _(điền)_ | _(điền)_ |
| KNOW | _(điền)_ | _(điền)_ | _(điền)_ |
| DECIDE | _(điền)_ | _(điền)_ | _(điền)_ |
| ACT | _(điền)_ | _(điền)_ | _(điền)_ |

- `first_fix` của bản v0 = _(điền)_. Nhóm có theo không, vì sao: _(điền)_
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: _(điền)_

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B? | _(điền)_ | _(điền)_ | _(điền)_ | _(điền)_ |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = _(điền)_, broken = _(điền)_, McNemar p = _(điền)_
- Ca bị thoái lui (nếu có) và lý do: _(điền)_
- Lỗi DECIDE còn lại: bao nhiêu lượt, xử lý thế nào: _(điền)_

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: _(điền)_; quy tắc bị chặn: _(điền)_
- Nếu HOLD: cần gì để qua: _(điền)_

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm): _(điền)_
