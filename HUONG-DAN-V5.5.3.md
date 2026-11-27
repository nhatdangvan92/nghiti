# NGHỈ TÍ V5.5.3 – Instant Loading

## 1. Render hiện tại
- Giải nén ZIP, cập nhật toàn bộ nội dung vào GitHub `nhatdangvan92/nghiti` nhánh main. Giữ cấu trúc thư mục `assets`, `engine`, `functions`, `vendor`.
- Render giữ nguyên `npm run build`, `npm start`, `/healthz` và biến môi trường. Không tạo service mới.
- Chờ log `NGHI TI V5.5.3` và kiểm tra https://nghiti.onrender.com/healthz.
- SQLite Free có thể mất dữ liệu khi redeploy; sao lưu nếu có dữ liệu cần giữ.

## 2. Cloudflare Pages
Mở https://dash.cloudflare.com/ → Workers & Pages → Create application → Pages → Connect to Git.
Chọn repo `nhatdangvan92/nghiti`, production branch `main`. Không chọn Worker thông thường hay chỉ upload HTML.

| Setting | Value |
| --- | --- |
| Project name | nghiti-break (nếu còn trống) |
| Framework preset | None |
| Root directory | để mặc định |
| Build command | npm run build:pages |
| Build output directory | dist |
| Build variable PUBLIC_SITE_URL | https://nghiti-break.pages.dev/ (đổi theo URL production thực tế) |
| Build variable NODE_VERSION | 22.22.0 hoặc Node 22 LTS được hỗ trợ |
| Runtime variable RENDER_BACKEND_URL | https://nghiti.onrender.com (mặc định) |

Deploy bằng Git integration để thư mục `functions/` hoạt động. URL trên chỉ là tên dự kiến, xác nhận URL Cloudflare cấp và cập nhật PUBLIC_SITE_URL nếu khác, rồi redeploy. Không nhập khóa OpenAI vào Cloudflare.

## 3. Sau deploy
- Mở URL Cloudflare bằng điện thoại. Nếu Safari chặn radio, bấm Bắt đầu nghỉ tí; hoặc chọn vào không bật radio. Radio cần Internet và stream thật còn hoạt động.
- Kiểm tra hai máy vào cùng phòng, chat, góp ý, QR và ảnh check-in. UI có thể mở trước khi chat kết nối.
- Sau khi xác nhận thành công, dùng URL mới để chia sẻ. Tùy chọn thêm PUBLIC_SITE_URL (URL Cloudflare thật) vào Render rồi deploy để link mời từ trang Render cũ cũng dẫn sang Cloudflare.
- Các thống kê, cài đặt local và PWA không tự chuyển giữa hai tên miền. Chat dùng chung backend.
- Có thể dừng monitor giữ máy chủ thức nếu không cần. Giám sát thực sự vẫn hữu ích. Các gói Free có giới hạn, chat vẫn chờ cold start.
- Nếu cần chi tiết hoặc gặp lỗi: đọc README.md phần V5.5.3 và TEST-LOG.txt.
