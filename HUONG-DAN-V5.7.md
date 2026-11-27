# NGHỈ TÍ V5.7 – Growth & Viral

## 1. Cập nhật Render hiện tại

1. Giải nén ZIP. Upload **toàn bộ nội dung bên trong** vào repo `nhatdangvan92/nghiti` (kể cả thư mục `og`, `engine`, `assets`, `vendor`, `functions`). Không upload nguyên file ZIP vào repo. Commit `Update V5.7 Growth & Viral`.
2. Render → dịch vụ nghiti hiện có → Manual Deploy nếu Auto-Deploy không chạy. Không tạo dịch vụ mới. Giữ `npm run build`, `npm start`, health check `/healthz`, Node 22+, tên miền `https://nghiti.onrender.com`.
3. Sau deploy mở trang chủ, `/kham-pha`, `/blog`, `/ca-phe-online`, `/sitemap.xml`, `/robots.txt` và `/quyen-rieng-tu`. Kiểm tra một lượt trên điện thoại.
4. Nếu đang sử dụng Turso, giữ nguyên `TURSO_DATABASE_URL` và `TURSO_AUTH_TOKEN`. V5.7 tự thêm bảng `growth_events` và `social_share` không sửa/xóa bảng cũ. Không cần nhập dữ liệu mẫu. Nếu chưa có Turso, SQLite vẫn hoạt động, nhưng ổ đĩa Render Free không đảm bảo giữ dữ liệu qua deploy/restart. Xem `HUONG-DAN-V5.6.md`.

## 2. Biến môi trường mới (Render → Environment)

| Key | Value | Bắt buộc? |
|---|---|---|
| `ADMIN_USERNAME` | Tên quản trị tự chọn; mặc định admin | Không |
| `ADMIN_PASSWORD` | Mật khẩu ngẫu nhiên riêng, tối thiểu 16 ký tự, nên 24+ | Có nếu mở Admin |
| `GA_MEASUREMENT_ID` | Mã GA4 dạng `G-...` của bạn | Không |
| `GOOGLE_SITE_VERIFICATION` | Chỉ chuỗi `content` trong thẻ HTML xác minh Search Console | Không |
| `PUBLIC_SITE_URL` | `https://nghiti.onrender.com/` (mặc định) | Không |

Giữ nguyên các biến cũ của AI, radio, thời tiết, Turso. Không đưa mật khẩu, API key, token cơ sở dữ liệu vào GitHub hoặc JavaScript trình duyệt. Lưu biến rồi deploy/restart. `GA_MEASUREMENT_ID` và mã xác minh Google là cấu hình công khai, không phải API key.

## 3. Admin Dashboard

Mở **https://nghiti.onrender.com/admin** qua HTTPS. Trình duyệt sẽ yêu cầu tên và mật khẩu (HTTP Basic Auth). Mật khẩu chưa cấu hình hoặc ngắn hơn 16 ký tự thì route trả 404. Không có mật khẩu mặc định, so sánh thông tin đăng nhập bằng hàm thời gian cố định, giới hạn 8 lần sai/15 phút theo địa chỉ kết nối máy chủ, không cache, không index, không gửi GA, không hiển thị tin chat hay thư. Render có thể gom địa chỉ proxy nên giới hạn này có thể ảnh hưởng nhiều người; tài khoản đúng vẫn được phép. Đóng phiên trình duyệt riêng tư để kết thúc phiên đăng nhập Basic Auth. Không chia sẻ URL kèm mật khẩu.

Chỉ số:
- Online thật: phiên SSE khác nhau đang kết nối (không tính AI; không phải số người đã xác minh danh tính).
- Lượt xem/trình duyệt hôm nay: chỉ các sự kiện của người đã đồng ý thống kê, khử trùng lặp theo ID sự kiện; trình duyệt theo cookie băm với ngày Việt Nam.
- Phiên nghỉ hoàn tất trong 7 ngày: đồng hồ tự kết thúc trên trang chủ (không tính nút kết thúc sớm). Sự kiện do client báo, không phải dữ liệu chống gian lận tuyệt đối.
- Nguồn truy cập (7 ngày), top trang, mã giới thiệu và lượt xem theo ngày. Mã giới thiệu tính số trình duyệt/ngày cộng dồn, một trình duyệt vào nhiều ngày có thể được tính nhiều lần. Không dùng dữ liệu này để trả thưởng tiền.
- Dữ liệu tự dọn sau 90 ngày khi cơ sở dữ liệu hoạt động. Admin đọc dữ liệu tổng hợp, không có công cụ quản lý tài khoản hoặc chỉnh bài trong V5.7.

## 4. Google Search Console

1. Mở https://search.google.com/search-console/ và đăng nhập Google.
2. Thêm tài sản **URL prefix** chính xác `https://nghiti.onrender.com/` (không dùng Domain property vì bạn không kiểm soát DNS của onrender.com).
3. Chọn phương thức HTML tag. Ví dụ nếu Google đưa `<meta name="google-site-verification" content="abc...">`, chỉ sao chép phần `abc...` (không sao chép thẻ HTML). Thêm vào Render `GOOGLE_SITE_VERIFICATION`. Deploy lại.
4. Mở View page source của trang chủ và xác nhận có thẻ meta. Bấm Verify trên Search Console.
5. Mở Sitemaps → gửi `sitemap.xml`. Tổng 39 URL: trang chủ, Khám phá, Blog, Chính sách quyền riêng tư và 35 trang bài viết. `/admin`, API, thư công khai và câu hỏi theo ngày không có trong sitemap.
6. Dùng URL Inspection để thử một số trang tiêu biểu; nếu được, yêu cầu lập chỉ mục. Không gửi lặp liên tục. Google tự quyết định việc lập chỉ mục và xếp hạng; sitemap không đảm bảo tăng traffic.

Tài liệu: https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap và https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls

## 5. Google Analytics 4 (không bắt buộc)

Tạo property GA4 → Data streams → Web → URL `https://nghiti.onrender.com`. Lấy Measurement ID `G-...` và đặt `GA_MEASUREMENT_ID`. Để tránh tự động ghi nhận URL hoặc tương tác không cần thiết, tắt Enhanced measurement của stream (ứng dụng gửi page_view và break_complete chủ động). Không cài thêm Google tag khác vào index. Không bật Google Signals/Ads khi chưa có thiết kế quyền riêng tư phù hợp.

Trước khi người dùng đồng ý, ứng dụng không tải Google tag và không gửi sự kiện thống kê nội bộ. Trang nội dung có lời mời nhỏ; trang giải lao có nút Cài đặt thống kê trong menu và hộp chào nếu xuất hiện. Sau khi đồng ý, client ghi lượt xem (không chứa nội dung chat, thư hay query string trong payload page_location) và gửi `break_complete` khi đồng hồ tự kết thúc. Trang lời nhắn công khai không tải Google Analytics. Có thể từ chối/thu hồi bất cứ lúc nào; không xóa hồi tố dữ liệu đã gửi. Sau khi tắt, ứng dụng ngừng gửi sự kiện mới, đặt cờ ga-disable và cập nhật trạng thái consent. Khi kiểm tra hãy mở trình duyệt riêng tư, truy cập blog, từ chối rồi kiểm tra Network; mở lại cài đặt đồng ý và kiểm tra Realtime/DebugView. Bản ZIP không chứa mã GA thật; kiểm thử GA đã mô phỏng tag, chưa kiểm chứng dịch vụ thật.

Thống kê nội bộ **không cần GA**, nhưng vẫn cần sự đồng ý của khách. Hướng dẫn Google: https://developers.google.com/tag-platform/security/guides/consent

## 6. SEO và nội dung

Các trang đọc trực tiếp HTML do máy chủ trả về, có H1, title, description, canonical, OG, CTA và liên kết nội bộ; không phụ thuộc JavaScript để đọc nội dung. `seo-content.txt` gồm 35 bản thảo biên tập riêng (20 landing, 15 blog); `seo-data.cjs` đọc danh sách. `/kham-pha` là mục lục landing, `/blog` là mục lục blog. `og/` chứa 35 PNG 1200×630; `make-og.py` dùng Pillow và Noto Sans hệ thống để tạo lại nếu cần (không cần Python để deploy, không phân phối font). `robots.txt` và `sitemap.xml` được tạo khi build; máy chủ cũng trả nội dung phù hợp với `PUBLIC_SITE_URL`. Không dùng keyword stuffing hay bài giả danh đối tác; từ khóa chưa có số liệu volume/ranking kiểm chứng. Nên theo dõi Search Console và cải thiện theo truy vấn thực tế.

## 7. Quảng bá và referral

Ví dụ link chiến dịch (chưa phải website đã deploy):
- TikTok: `https://nghiti.onrender.com/?utm_source=tiktok`
- Facebook: `https://nghiti.onrender.com/?utm_source=facebook`
- Threads: `https://nghiti.onrender.com/?utm_source=threads`
- Zalo: `https://nghiti.onrender.com/?utm_source=zalo`
- Video cà phê: `https://nghiti.onrender.com/ca-phe-online?utm_source=tiktok`

Khi chia sẻ lời mời bằng link hoặc chia sẻ câu hỏi/thư, trình duyệt tạo mã ngẫu nhiên `ref=r-...` và gắn vào link. Người nhận đồng ý thống kê thì dashboard ghi nguồn và mã giới thiệu; tự mở mã của mình không tính referral. QR cũ vẫn giữ URL phòng gốc, không chứa mã giới thiệu cá nhân. Nguồn referrer có thể bị app mạng xã hội ẩn; gắn UTM để phân biệt. Không có dữ liệu thật cho đến khi người dùng thực tế đồng ý và truy cập.

## 8. Chia sẻ cộng đồng an toàn

- Câu hỏi hằng ngày: mở Chuyện phiếm → Chia sẻ câu hỏi. Link `/cau-hoi/YYYY-MM-DD` cho câu hỏi trong 90 ngày, có nút vào trả lời. Câu hỏi thuộc ngân hàng website nên không cần xin phép tác giả người dùng.
- Trả lời và thư: checkbox cho phép công khai mặc định bỏ chọn, chỉ bật trước khi gửi nếu muốn. Người đọc đã được phép có thể chọn Chia sẻ link. Tác giả xem lại link trong Thông báo tương tác.
- Tác giả có thể thu hồi trong Thông báo tương tác; server kiểm tra quyền bằng định danh từ cookie, link cũ trả 404. Nội dung ẩn hoặc đủ ba báo cáo cũng không còn hiển thị công khai. Câu trả lời/thư cũ không có đồng ý thì mặc định không công khai. Link chia sẻ không hiển thị tên người gửi, noindex và no-store. Nội dung được HTML-escape, không đưa vào meta OG của thư. Không thể thu hồi bản chụp/bản sao bên ngoài.
- Xem `/quyen-rieng-tu` trước khi quảng bá. Chính sách là bản mô tả tính năng hiện tại, không thay thế rà soát pháp lý/đầu mối liên hệ theo pháp luật áp dụng. Không đăng nội dung cá nhân hoặc bí mật.

## 9. Kiểm thử và giới hạn

`npm run build`, `npm run test:growth`, `npm test`, `npm run test:social`, `npm run test:ai`. Các test Python dùng Playwright + Chromium (không cần trên Render). Chi tiết `TEST-LOG.txt`.

V5.7 được thiết kế cho Render hiện tại. `npm run build:pages` vẫn tạo shell và nội dung SEO tĩnh; proxy API cũ giữ nguyên, bổ sung growth endpoint. Tuy nhiên Admin và link chia sẻ động cần máy chủ Render; bản Pages chưa triển khai/xác nhận đầy đủ luồng thống kê mới và chia sẻ động. Không đổi hosting trong lần cập nhật này.

Chưa kết nối thực tế Google Analytics, Search Console, Turso, OpenAI hay deploy lên Render production trong môi trường kiểm thử; chưa kiểm thử iPhone thật, radio stream thật, chịu tải lớn hay ứng dụng TikTok/Facebook in-app. Không cam kết Google sẽ index hoặc traffic sẽ tăng.
