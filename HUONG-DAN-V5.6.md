# NGHỈ TÍ V5.6 – Social Break

## 1. Cập nhật lên website đang dùng
1. Giải nén ZIP. Mở repository https://github.com/nhatdangvan92/nghiti.
2. Upload toàn bộ file/thư mục bên trong ZIP vào thư mục gốc repo (không upload ZIP hoặc thư mục ngoài). Commit `Update V5.6 Social Break`.
3. Giữ nguyên Render service `nghiti`, Build Command `npm run build`, Start Command `npm start`, Node 22.13 trở lên (<25), health check `/healthz`, các Environment Variables cũ. Không tạo service mới. Nếu Auto-Deploy tắt, dùng Manual Deploy → Deploy latest commit.
4. Sau khi log báo `NGHI TI V5.6.0`, mở https://nghiti.onrender.com. Reload; nếu PWA vẫn cũ, đóng và mở lại. Cold start Render Free vẫn có thể xảy ra.

## 2. Lưu trữ cộng đồng lâu dài (khuyến nghị trước khi công bố)
Mặc định app chạy được với SQLite (`DATA_DIR` hoặc `data/reports.sqlite`), nhưng ổ đĩa Render Free không bền vững qua deploy/restart. Có hỗ trợ Turso/libSQL từ xa bằng HTTPS, không cần cài package ngoài. Không tự chuyển dữ liệu SQLite cũ sang Turso. Nên cấu hình ngay khi ra mắt tính năng cộng đồng để tránh hai kho dữ liệu khác nhau.

- Mở https://turso.tech/ và tạo tài khoản. Tạo cơ sở dữ liệu libSQL hỗ trợ Hrana HTTP `/v2/pipeline`, ví dụ `nghiti-social`. Xem gói miễn phí và giới hạn tại https://turso.tech/pricing. Lấy Database URL (`libsql://...` hoặc `https://...`) và tạo database auth token có quyền đọc/ghi.
- Render → service `nghiti` → Environment → Add Environment Variable:
  - `TURSO_DATABASE_URL` = Database URL vừa sao chép
  - `TURSO_AUTH_TOKEN` = auth token vừa tạo
- Lưu và deploy lại. Không đưa token vào GitHub, file HTML, ảnh chụp hay chat. Nếu lộ, thu hồi và tạo token khác. Hai biến phải có đầy đủ. Bảng social_* sẽ tự tạo khi có yêu cầu cộng đồng đầu tiên. Khi chỉ có một biến, máy chủ sẽ báo lỗi cấu hình; khi kết nối remote lỗi, chức năng cộng đồng báo lỗi thay vì ghi sang SQLite.
- Thử gửi câu trả lời, đọc thư từ trình duyệt khác, kiểm tra thông báo; redeploy rồi kiểm tra nội dung còn tồn tại. Nếu bảng Chuyện phiếm không còn dòng “Dữ liệu thử nghiệm · chưa bật lưu trữ đám mây” và truy xuất/gửi thành công, remote đã hoạt động theo cấu hình.
- Turso chỉ dùng cho **dữ liệu cộng đồng mới** (câu trả lời, thư, lượt thích, lượt đọc, báo cáo, đã xem thông báo). Feedback/report chat cũ vẫn lưu SQLite; lịch sử chat tức thời và lời mời cụng ly vẫn lưu RAM. Có thể sao lưu từ nhà cung cấp DB. Không có tự động di chuyển dữ liệu hay sao lưu giữa hai kho.
- Đã kiểm thử remote adapter bằng mock đúng dạng HTTP pipeline, chưa kiểm thử với tài khoản Turso thật. Cần thực hiện bước xác minh trên Render.

## 3. Quy tắc cộng đồng
- Chuyện phiếm: một trong 365 câu hỏi khác nhau (73 chủ đề × 5 cách đặt câu hỏi), đổi lúc 00:00 giờ Việt Nam; lịch sử xem tối đa 90 ngày, tối đa 60 câu trả lời/ngày trong giao diện. Gửi tối đa 5 câu trả lời/ngày, 200 ký tự, không trùng lặp. Không có câu trả lời giả.
- Hộp thư: mỗi thiết bị gửi 1 thư và nhận 1 thư/ngày; không tự nhận thư của mình, không nhận lại thư đã đọc vào ngày khác; nếu chưa có thư thì báo thật. Một thư có thể đến nhiều người. Có tim/báo cáo, người gửi xem lượt đọc/lượt tim trong mục Thông báo.
- Cụng ly: chọn ngẫu nhiên người đang mở phiên thật trong cùng phòng, đã bật nhận lời mời, không phải bot; chờ 20 giây, tối đa 4 lời mời/phút. Người nhận có quyền từ chối. Hiệu ứng đồng bộ qua SSE; âm thanh tuân theo nút bật/tắt âm thanh; không làm giảm thời gian nghỉ. Không hoạt động ở phòng im lặng, Zen/Office hoặc khi phiên kết thúc; chỉ hỗ trợ một Render instance (RAM).
- Thông báo trong app được lấy khi kết nối lại hoặc mỗi phút, không phải thông báo push ngoài web. Cùng trình duyệt/cookie (cookie HttpOnly 180 ngày) giữ quyền nhận thông báo, không có tài khoản hay đồng bộ nhiều thiết bị; xóa cookie sẽ mất liên kết với nội dung cũ.
- Nội dung có lọc sơ bộ từ tục, liên kết, số điện thoại và email; không thay thế kiểm duyệt con người. Ba báo cáo khác thiết bị sẽ tự ẩn bài. Quản trị viên có thể xem các bảng `social_posts`, `social_reports` từ DB dashboard, dùng truy vấn `SELECT p.id,p.kind,p.text,COUNT(r.actor) AS reports FROM social_posts p JOIN social_reports r ON r.post=p.id GROUP BY p.id ORDER BY reports DESC;` và ẩn bài bằng `UPDATE social_posts SET hidden=1 WHERE id='ID_BAI_VIET';`. Chưa có trang admin. Không công khai token hoặc dữ liệu nhận dạng. Dữ liệu cộng đồng không tự xóa sau 90 ngày; cần có chính sách lưu giữ và kiểm duyệt trước khi mở rộng công chúng.

## 4. Chạy thử máy tính
Node >=22.13 <25. Tại thư mục gốc: `npm run build`, `npm start`, mở http://localhost:3000. Dùng cửa sổ ẩn danh hoặc trình duyệt khác cho người thứ hai, không dùng hai tab cùng cookie. Demo HTML chỉ xem giao diện; cần server cho tính năng cộng đồng.

## 5. Kiểm thử
`node social-test.cjs`, `node social-store-test.cjs`, `npm test`. Các test Python cần Playwright + Chromium tại `/usr/bin/chromium`. `social-ui-test.py` dùng bridge HTTP/SSE vì môi trường test hạn chế navigation; radio thật được mock. File TEST-LOG.txt mô tả kết quả thực tế. Không có thông tin bí mật hoặc dữ liệu người dùng thật trong ZIP.
