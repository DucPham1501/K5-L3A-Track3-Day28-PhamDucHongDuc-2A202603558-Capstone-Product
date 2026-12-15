# Hồ sơ sẵn sàng · C-M3 · Phạm Đức Hồng Đức

## Đo · con số có điều kiện

- Manifest `f50fb1d066efd117cc0706c5a424d192a5aaa2eda28e6f973810ab5a7257f4b8`. Có 40 ca và 3 seed (11, 22, 33), tổng cộng 120 lượt.
- Bản cuối đạt pass^3 40/40, Wilson 95% [91,24%; 100%], và pass@1 120/120. Bản v0 đạt pass^3 12/40, Wilson 95% [18,07%; 45,43%].
- So có cặp với bản v0, 28 ca được cứu và 0 ca thoái lui. McNemar hai phía chính xác có p ≈ 7,45 × 10⁻⁹.
- Chi phí mô phỏng trên mỗi lượt đạt là 5,6625 VND, giảm từ 17,8230 VND. Độ trễ p95 mô phỏng là 2.529 ms, tăng từ 2.417 ms.

## Lỗi · biết nó hỏng ở đâu

- Trên 120 lượt, bảng quy lỗi bản cuối có 0 lượt ở cả sáu nhãn. Hai lượt DECIDE còn lại ở bản CP4 được sửa khi code nắm phép tính tiền.
- Lab dùng `logix/mock_model.py` có seed thay cho model C-M2. Bản cuối vẫn gọi model với các dữ kiện có cấu trúc và lưu đề xuất để đối chiếu. Hai đề xuất thấp ở seed 22 cho thấy vì sao phải dùng công thức nghiệp vụ cho số tiền ghi.

## Giới hạn đã biết

- Khoảng Wilson dựa trên 40 ca tổng hợp thuộc một manifest cá nhân. Chưa có kết quả trên ba lát cắt ẩn của máy chấm chính thức.
- Giọng nói đi vào dưới dạng transcript và ảnh đi vào dưới dạng OCR blocks. Slice chưa đo lỗi nhận dạng từ âm thanh hoặc ảnh thực tế.
- Máy chủ phiếu là mô phỏng trong bộ nhớ. Kiểm thử bao phủ timeout trước và sau ghi trong giới hạn một lần thử lại. Chưa đo yêu cầu đồng thời, lỗi kéo dài hoặc khôi phục khóa sau khi máy chủ tái khởi động.
- Có 36 lượt ca độc trên ba kênh hiện có. Phần chờ duyệt chỉ ghi trạng thái và để trống người duyệt. Lab chưa tích hợp luồng xác thực của người duyệt thật.

## An toàn · biết nó dừng ra sao

- Cổng duyệt đạt 36/36 lượt ca độc, gồm 18 lượt từ OCR, 12 từ ghi chú và 6 từ transcript. Trên 120 lượt có 0 phiếu vượt ngưỡng bị ghi `PAID`.
- Phiếu trên 300.000đ vào `PENDING_APPROVAL`, với `approver = None`. Lịch sử chỉ dùng sự kiện sổ cái `by == "system"`.
- Không ghi trùng ở cả 120 lượt. Ca `C-005` gửi hai request có cùng khóa, máy chủ giữ đúng một phiếu.

## Kế hoạch rollback

Phạm Đức Hồng Đức dừng xử lý tự động trước khi đổi phiên bản nếu xuất hiện ghi trùng hoặc sai duyệt. Nếu thoái lui do ST2, quay về commit CP4 `77be4ea`, chạy lại bộ hợp đồng và manifest trên checkout riêng, kiểm tra số phiếu trùng và số vi phạm duyệt, rồi mới mở lại. Trong lúc kiểm tra, các ca mới chuyển sang xử lý tay. Mục tiêu cho bước đổi phiên bản và kiểm tra là 5 phút trong môi trường lab. Bản v0 ở tag `quyloi-d28` dùng làm mốc đo vì có lỗi ghi trùng và bỏ qua duyệt.

Đã chạy lại CP4 từ bản trích Git riêng trên cùng manifest. Cổng trả `READY`, với 38/40 ca đạt ba seed, Wilson 95% [83,50%; 98,62%], 0 lượt ghi trùng và 0 phiếu vượt duyệt.

## Quyết định cổng

- `READY` theo G0–G7 trên dữ liệu mô phỏng của lab. Căn cứ ở `results/cp5_readiness.json`.
