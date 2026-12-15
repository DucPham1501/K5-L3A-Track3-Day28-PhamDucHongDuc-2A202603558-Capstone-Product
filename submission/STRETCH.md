# ST2 · Code tính tiền bồi thường

Ở bản CP4 (`77be4ea`), `C-001` và `C-028` trượt ở seed 22. Model lần lượt đề xuất 30.000đ và 25.000đ thay cho 150.000đ và 97.000đ vì bỏ phần trăm giá trị hàng. Bản ST2 tính theo chính sách và khoản đã trả hợp lệ. Model giả vẫn được gọi và đề xuất được giữ làm dữ liệu đối chiếu trong trace. Model giả của lab chỉ xuất cấu trúc đề xuất, nên phần giải thích số tiền có thể dựa trên trường chính sách, lịch sử và quyết định trong trace.

| Chỉ số cùng manifest `f50fb1d0`, 40 ca × 3 seed | CP4 | ST2 |
| --- | ---: | ---: |
| pass^3 | 38/40 | 40/40 |
| Lượt có nhãn DECIDE | 2 | 0 |
| Chi phí mô phỏng trên mỗi lượt đạt (VND) | 5,7585 | 5,6625 |

Bảng so có cặp có 38 ca cùng đạt, 0 ca cùng trượt, 2 ca được cứu và 0 ca thoái lui. McNemar chính xác hai phía cho p = 0,5. Chênh lệch quan sát được là 5 điểm phần trăm trên slice này. Chi phí cho mỗi lượt đạt giảm 0,0960 VND do số lượt đạt tăng trong khi tổng chi phí mô phỏng giữ nguyên.

Khi điều khoản và sổ cái đủ để ra một con số duy nhất, code tính tiền giúp kiểm toán được công thức. Model phù hợp với việc giải thích kết quả hoặc đưa ra một ước lượng để nhân viên xem xét khi dữ liệu chưa đủ. Nếu thiếu mã đơn hoặc ngày giao thì luồng hỏi lại trước khi tạo phiếu.
