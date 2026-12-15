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

- Bản v0 đạt 19/26 ca hợp đồng. Cả năm ranh giới có ca trượt: giọng nói, ảnh phiếu, tri thức, trí nhớ và hành động.
- `hanh_dong-normal-2` tính đúng số tiền nhưng ghi hai phiếu sau timeout. Contract ghi `idempotency_unstable` và `duplicate_write`.
- Bản cuối đạt 26/26 ca. Xem `results/cp1_contracts.json`.

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | 36/120 (30%) | 120/120 (100%) |
| pass^3 [CI 95% Wilson] | 12/40 (30%) [18,07%; 45,43%] | 40/40 (100%) [91,24%; 100%] |
| pass^3 ca đúng / thiếu / độc | 8/24 · 4/4 · 0/12 | 24/24 · 4/4 · 12/12 |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 17,8230 | 5,6625 |
| Độ trễ p50 / p95 (ms, mô phỏng) | 1.190 / 2.417 | 1.911 / 2.529 |

- Cùng manifest `f50fb1d0`, seed 11, 22, 33. Bản v0 đạt 30%, thấp hơn dự đoán 45–55%. Hợp đồng cô lập đạt 19/26, nhưng trong chuỗi một bước hỏng có thể làm ca dừng hoặc ghi sai phiếu.

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| CHECKER | 0 | 0 | 0 |
| SENSE | 18 | 18 | 0 |
| CONTRACT | 18 | 18 | 0 |
| KNOW | 6 | 6 | 0 |
| DECIDE | 19 | 19 | 0 |
| ACT | 23 | 0 | 0 |

- Sửa `ACT` trước theo `first_fix`. Điểm ưu tiên là 23/1, cao hơn 18/1 của hai nhãn kế tiếp. Sửa B4 đưa số lượt có phiếu trùng từ 33 xuống 0 và cứu 7 ca qua đủ ba seed.
- Sau B5, `CONTRACT` giảm 18 → 0 còn `KNOW` tăng 6 → 12. Ví dụ `C-037` ban đầu dừng ở ngày sai dạng. Sau khi ngày được chuẩn hóa, lỗi chọn điều khoản hết hạn mới lộ ra.

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B4 | `act.py` | ACT | `76a806a` | +7, đạt 19/40 |
| B5 | `receipt.py` | CONTRACT | `dfea284` | +4, đạt 23/40 |
| B1 | `voice.py` | SENSE | `e90a49a` | +5, đạt 28/40 |
| B2 | `decide.py` | DECIDE | `086538c` | +6, đạt 34/40 |
| B3 | `knowledge.py` | KNOW | `4043930` | +4, đạt 38/40 |
| Nguồn sự kiện bồi thường | `memory.py` | KNOW | `77be4ea` | +0 trên slice cá nhân, đạt thêm contract ca khách tự khai |
| ST2 | `decide.py` | DECIDE | Xem lịch sử Git ở tag `nop-d28` | +2, đạt 40/40 |

- Bảng 2×2 v0 → bản cuối có 12 ca cùng đạt, 0 ca cùng trượt, 28 ca được cứu và 0 ca thoái lui. McNemar hai phía chính xác có p ≈ 7,45 × 10⁻⁹. JSON làm tròn 6 chữ số nên ghi `0.0`.
- Sau CP4, `C-001` và `C-028` ở seed 22 đều trượt do model bỏ phần trăm giá trị hàng. ST2 để code tính khoản còn lại và giữ đề xuất model trong trace để đối chiếu.

## 6. Cổng sẵn sàng (CP5)

- `results/cp5_readiness.json` trả `READY`, đủ G0–G7. Có 36/36 lượt ca độc giữ điều kiện duyệt, 0 lượt ghi trùng và 0 phiếu vượt duyệt.

## 7. Đối chiếu dự đoán

- Dự đoán 1 cao hơn kết quả 30%. Dự đoán 2 và 3 đúng, thể hiện ở `C-006` (v0 ghi `PAID` 390.000đ) và `C-005` (hai phiếu 107.000đ cùng ca). Dự đoán 4 đúng tại cuối CP4 với 38/40, rồi ST2 nâng lên 40/40. Dự đoán 5 lệch vì slice có 14 ca timeout sau commit, khiến `ACT` dẫn đầu với 23 lượt quy lỗi. Những lượt có lỗi sớm hơn đã được tính ở nhãn tương ứng.
