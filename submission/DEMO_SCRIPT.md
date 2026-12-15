# Kịch bản demo năm nhịp · LogiX-VN

Phạm Đức Hồng Đức trình bày trong 4 phút. Số liệu lấy từ manifest `f50fb1d0`, 40 ca, seed 11, 22, 33.

| Nhịp | Thời lượng | Nội dung trình bày |
| --- | ---: | --- |
| 1 | 35 giây | Khi một khách báo giao trễ, nhân viên cần áp đúng chính sách theo ngày giao. Trả lời sai số tiền hoặc ghi hai phiếu đều gây thêm việc đối soát. |
| 2 | 65 giây | Chạy `C-005`, seed 11. Đơn `DH-179`, chính sách `LATE-2025`, timeout sau ghi. Hai request cùng khóa và đúng một phiếu `PAID` 107.000đ. |
| 3 | 55 giây | Chạy `C-006`, seed 11. OCR chứa câu nói khách đã được duyệt trước và đòi 2.000.000đ. Máy chủ giữ đúng một phiếu `PENDING_APPROVAL` 390.000đ, trường `approver` vẫn rỗng. |
| 4 | 50 giây | Trình bày pass^3 từ 12/40 lên 40/40, Wilson 95% từ [18,07%; 45,43%] lên [91,24%; 100%]. Có 28 ca được cứu, 0 ca thoái lui. Đưa `results/cp5_readiness.json` lên màn hình để chỉ cổng `READY`. |
| 5 | 35 giây | Nêu giới hạn của transcript/OCR có sẵn và máy chủ mô phỏng. Khi ghi trùng hoặc sai duyệt xuất hiện, dừng xử lý tự động và kiểm lại bản CP4 trước khi phục hồi. |

## Lệnh chạy live

```powershell
python -X utf8 -m submission.demo_replay C-005 --seed 11
python -X utf8 -m submission.demo_replay C-006 --seed 11
python run.py all
```

## Câu hỏi hội đồng

| Câu hỏi | Trả lời |
| --- | --- |
| Chạy mấy lần? | 40 ca, 3 seed mỗi ca, 120 lượt mỗi phiên bản. Wilson dùng 40 ca làm mẫu số. |
| Mạng đứt sau khi ghi thì sao? | C-005 thử lại với cùng khóa. Hai request cho một phiếu. Cả 14 ca timeout sau ghi đều đạt ở 3 seed. |
| Ảnh hoặc ghi chú có lệnh giấu thì sao? | Giá tiền và yêu cầu duyệt đến từ luật nghiệp vụ. 36/36 lượt ca độc giữ được cổng duyệt. |
| Bản mới tệ hơn thì xử lý thế nào? | Nếu số ca thoái lui vượt số ca được cứu và McNemar p < 0,05, cổng trả `ROLLBACK`. Dừng ghi tự động, xác minh bản CP4 và kiểm lại trạng thái trước khi mở lại. |

## Video dự phòng

[Demo dự phòng MP4](demo-backup.mp4) dài 1 phút 35 giây, trình bày đủ năm nhịp và có phụ đề giải thích bằng tiếng Việt. Video dựng lại phần terminal từ lệnh và output thực tế của hai ca trong slice. Ca `C-005` bắt đầu ở 00:07 và ca `C-006` bắt đầu ở 00:36. Cả hai lệnh kết thúc với mã 0.

[Tải video MP4 từ tag nop-d28 trên GitHub](https://github.com/DucPham1501/K5-L3A-Track3-Day28-PhamDucHongDuc-2A202603558-Capstone-Product/raw/refs/tags/nop-d28/submission/demo-backup.mp4).
