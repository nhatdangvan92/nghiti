# V5.6.3 – Contextual Chat

Gợi ý sử dụng nhỏ 11–13 px, mờ hơn chat, giữ hiệu ứng từ dưới lên. Nút ⋯ chuyển lên góc trên trái cạnh tên trang. Chủ đề chuyện phiếm giữ kiểu chữ cũ. Dùng cùng cấu hình Render/Turso và tên miền.

# V5.6 – Social Break

Xem [hướng dẫn V5.6](HUONG-DAN-V5.6.md) để cập nhật và bật lưu trữ cộng đồng lâu dài. Các phần dưới là tài liệu những phiên bản trước, giữ lại để tham khảo.

# NGHỈ TÍ V5.5.1 — Immersive Break

Website giải lao tối giản, góc nhìn thứ nhất. Mở trang và nghỉ ngay, không cần đăng ký. Hai đồ uống duy nhất: cà phê đen đá và trà đá. Năm phòng: Sân thượng Office (mặc định), Quán cà phê, Trà đá vỉa hè, Góc mưa, Phòng im lặng. Đồ uống độc lập với phòng. Bản 5.3 là dự án kế thừa 5.2 đã loại bỏ chế độ cũ không phù hợp định hướng.

## Chạy thử
- Demo HTML độc lập: mở `index.html` trực tiếp bằng Chrome/Edge/Safari. Không cần mạng, không có người chơi thật. Chat chỉ hiển thị nội dung bạn nhập và lời chào bot demo. Bản tin trực tiếp và danh mục radio cần chạy máy chủ. Khi chạy trên HTTP, thêm `?demo=1` nếu muốn demo offline.
- Online: cài Node.js 22.13+ (khuyến nghị Node 22 LTS). Chạy `START-WINDOWS.bat` hoặc `npm start`. Mở http://localhost:3000. Không cần npm install (không có thư viện ngoài).
- Test điện thoại cùng Wi-Fi: chạy máy chủ trên PC, dùng `ipconfig` để tìm IPv4 Wi-Fi, mở `http://<IPv4>:3000` trên điện thoại. Cho phép Firewall trên mạng Private đáng tin cậy. Không dùng localhost trên điện thoại.
- Chạm biểu tượng nhạc để mở âm thanh (trình duyệt yêu cầu thao tác người dùng). Nút ☕ và 🧊 đổi đồ uống; chọn phòng, đài FM và nhạc trực tiếp ở thanh điều khiển; menu ⋯ chỉnh âm lượng. Chạm nền để nhập chat; lịch sử trong menu. Khi kết thúc phiên chọn nghỉ tiếp nếu muốn. Không tự lặp.

## Triển khai online
Tạo repository GitHub mới, upload toàn bộ nội dung ZIP (không upload ZIP nguyên khối; package.json, render.yaml và server.cjs phải ở thư mục gốc). Render Dashboard → New → Blueprint → kết nối repository → xem lại chi phí → Deploy. Hoặc Web Service với build `npm run build`, start `npm start`, health `/healthz`. Cấu hình mẫu dùng một instance Node và biến NODE_ENV=production để cookie Secure trên HTTPS. Không chạy nhiều instance vì SSE, session, chat lưu trong RAM. Gói free có thể ngủ và mất dữ liệu báo cáo khi redeploy; nếu vận hành thực tế, dùng persistent disk trên gói hỗ trợ, đặt DATA_DIR vào mount path, ví dụ /var/data. Đường link công khai lấy tại dashboard Render sau khi Live. Chưa có hosting công khai sẵn.

## Thành phần và chỉnh sửa
- `template.html`, `styles.css`, `app.js`, `config.js`, `engine/*` là nguồn chỉnh sửa.
- `assets/hand-back.webp` và `hand-front.webp`: hai lớp cắt từ concept bàn tay đã thiết kế cho dự án, kết hợp cẳng tay vẽ Canvas. Không dùng ảnh màn hình làm nền. Cả hai ly giữ mức nước, đá, giọt nước và chuyển động độc lập. Texture đồ uống và đáy ly được trích từ hai ảnh mẫu do người dùng cung cấp; đồ họa ly được dựng lại theo góc cầm tay, không sử dụng ảnh nền nguyên khối.
- `npm run build` tạo lại `index.html` độc lập, nhúng texture WebP bằng data URI. Không sửa trực tiếp HTML đã build nếu muốn thay đổi nguồn.
- Âm thanh Web Audio stereo tổng hợp: nền năm phòng, chuyển âm lượng mượt, tiếng nhấp, đá, rót và âm thanh môi trường. Phòng im lặng không phát nền. Không dùng bản thu thực. Tạm dừng thời gian và giảm âm thanh khi tab ẩn.
- `server.cjs`: HTTP/SSE, phiên khách, đếm online thực, lịch sử RAM tối đa 50 tin/phòng, kiểm tra phòng, giới hạn tốc độ, lọc cơ bản, báo cáo SQLite (30 ngày). Không có bảng quản trị và chưa có bộ kiểm duyệt toàn diện.
- Thời lượng mặc định 90 giây (01:30), có thể chọn 150, 180, 300 hoặc 600 giây; 10 lần nhấp chia đều theo thời lượng; đồng hồ và thanh điều khiển luôn hiện ở chế độ thường (trừ thanh điều khiển tạm ẩn khi nhập chat), tối đa 5 tin nổi trong 10 giây. Tùy chỉnh ở config.js.

## Kiểm thử
`node session-test.cjs` kiểm tra mô hình thời gian; `npm test` kiểm tra máy chủ thật bằng HTTP/SSE. `python ui-test.py` dùng Playwright/Chromium và HTML ép chế độ offline (chỉ cho kiểm thử, không ảnh hưởng bản bàn giao). Công cụ kiểm thử Python là tùy chọn, không cần để chạy app.

Giới hạn: chưa thử Safari/Android thật, chưa kiểm thử trình duyệt online toàn trình hoặc tải 100 người đồng thời. Chất lượng âm thanh là mô phỏng, chưa phải ASMR thu thực tế. Chưa có hệ thống quản trị/moderation hoàn chỉnh. Cần rà soát pháp lý dịch vụ chat và dữ liệu cá nhân trước khi phát hành công khai.

## V5.4 — Bot, bản tin và radio
- 12 biệt danh đồng nghiệp ảo luân phiên có biểu tượng ✦ riêng, không được tính là người online. Khi có người kết nối, tự luân phiên lời chào, thời tiết và tin mới mỗi 45 giây; không hoạt động trong phòng im lặng. Tin tự động không có dữ liệu nguồn sẽ được bỏ qua, không tạo tin giả. Người dùng có thể tắt bot trong menu. Gõ `/bot`, `/thoitiet`, `/tintuc` (giới hạn mỗi phòng 45 giây). Xem link nguồn trong Lịch sử trò chuyện hoặc Bản tin hôm nay.
- Thời tiết mặc định TP. Hồ Chí Minh, dự báo trong ngày theo giờ Việt Nam, nhiệt độ thấp/cao và xác suất mưa tối đa. Đổi địa điểm bằng WEATHER_CITY, WEATHER_LAT, WEATHER_LON ở Render Environment. Nguồn Open-Meteo (https://open-meteo.com/), CC BY 4.0; API free chỉ dành cho mục đích phi thương mại, cần gói thích hợp khi thương mại hóa: https://open-meteo.com/en/terms.
- Tin mới: RSS chính thức VnExpress https://vnexpress.net/rss/tin-moi-nhat.rss; chỉ tiêu đề và link, không sao chép bài báo. Điều khoản https://vnexpress.net/rss: miễn phí cho cá nhân và tổ chức phi lợi nhuận; cần xin phép nếu sử dụng thương mại/không thuộc phạm vi này. Đặt ENABLE_RSS=0 để tắt nguồn. Không có khẳng định app được VnExpress cấp phép.
- Bot không cần khóa API để hoạt động theo kịch bản. Để tạo lời chào bằng AI, cấu hình OPENAI_API_KEY và OPENAI_MODEL (tên model có quyền dùng trong tài khoản API) ở môi trường máy chủ, tuyệt đối không ghi khóa vào GitHub hay HTML. API Responses với store=false, chỉ gửi yêu cầu tạo câu chào chung, không gửi chat/biệt danh của người dùng; cache câu chào 10 phút, có fallback nếu lỗi. API có thể mất phí riêng. Bot chưa trả lời câu hỏi tùy ý bằng LLM. ENABLE_BOT=0 tắt bot tự động và lệnh bot phía server.
- Chọn nhạc và đài FM trực tiếp từ thanh điều khiển; menu ⋯ có âm lượng và nguồn radio. Ba bản nhạc không lời gốc tạo bằng mã, không lấy bản ghi âm hoặc giai điệu bài hát thương mại; nghe được offline. Âm lượng nhạc/radio độc lập với âm thanh môi trường, nút dừng riêng. Radio chỉ phát một kênh/lần, qua URL HTTPS từ Radio Browser (https://www.radio-browser.info/), chỉ lọc kênh báo hoạt động MP3/AAC/OGG không dùng HLS; không proxy/rebroadcast. Không đảm bảo tất cả kênh VOV có trong danh mục hay phát được ở mọi trình duyệt. Có link trang chính thức VOV Media https://vovmedia.vn/radio/ khi stream không hoạt động. Radio không mặc nhiên miễn bản quyền; kiểm tra quyền nhúng/phát trước khi phát hành thương mại. Nhạc và radio chỉ phát sau thao tác người dùng, radio dừng khi tab ẩn. Không có đồng bộ cùng nghe giữa người dùng.
- API cache: thời tiết 30 phút, RSS 10 phút, radio 60 phút; lỗi upstream hiển thị trạng thái chưa lấy được dữ liệu. Bản demo offline không tạo thời tiết hoặc tin tức giả. Bản test chưa xác minh nguồn trực tiếp do DNS của môi trường kiểm thử bị chặn.
- Kiểm thử bổ sung: `node feed-test.cjs`, `node bot-server-test.cjs`, `python media-test.py`. File test-feed-preload.cjs chỉ là fixture kiểm thử, không được sử dụng khi npm start. Bài kiểm thử bot server dùng nguồn giả lập được đánh dấu rõ. Chưa thử API AI thật (không có API key), radio thực tế, Safari/iPhone/Android thật.

## V5.4.1 — Điều khiển nhanh
- Chọn không gian, FM và nhạc ngay màn hình chính, có nút dừng phát riêng. FM tự tải danh mục khi mở bản online; có mục tải lại. Bản demo ngoại tuyến chỉ phát nhạc tự tạo, không lấy danh mục FM.
- 12 biệt danh văn phòng luân phiên (ví dụ Chị Hạnh Kế toán, Anh Minh IT), biểu tượng ✦ trước tên hiển thị trên chat và lịch sử, có chú giải đồng nghiệp ảo. Tất cả dùng UID bot cũ để bật/tắt và không tính vào online.
- Chạm trực tiếp phần ly để nhấp 5% dung tích ban đầu, có giới hạn 450ms giữa các lần chạm. Không mở chat khi chạm ly. Nhấp tự động 10% sau mỗi 1/10 thời lượng phiên cho đến khi hết nước. Chạm ly không thay đổi đồng hồ; hết nước sớm vẫn chờ hết phiên hoặc chọn bắt đầu phiên mới từ cài đặt.

## V5.4.2 — Icon và thời lượng nghỉ
- Bốn icon chọn nhanh: không gian, radio FM, nhạc, đồng hồ. Chạm icon mở danh sách native của trình duyệt/điện thoại.
- 01:30 mặc định mỗi lần mở trang; giữ thêm 02:30 từ bản trước, 03:00, 05:00, 10:00. Đổi thời lượng bắt đầu phiên mới với ly đầy; chọn nghỉ tiếp giữ thời lượng hiện tại. Đổi phòng không đặt lại thời gian.
- Bỏ hậu tố chữ Bot sau tên; biểu tượng ✦ và chú giải Đồng nghiệp ảo vẫn hiển thị để không gây nhầm lẫn với người thật.

## V5.5 — Immersive Break
- Menu ⋯ → Zen: chỉ giữ ly nước và âm thanh, không hiện chat/đồng hồ; thoát bằng ×, Esc hoặc chạm hai lần nền. Office: chỉ hiện đồng hồ và trạng thái nhạc/radio, có nút dừng nhạc và thoát. Cả hai giữ nguyên phiên đang chạy.
- Bộ trộn âm thanh: 5 lớp tổng hợp mưa, gió, phố, quán cà phê, quạt; chỉnh riêng, lưu cấu hình trên thiết bị; hai preset. Bật ♫ để nghe. Phối âm riêng thay nền mặc định của phòng; phòng im lặng luôn tắt nền, nhạc chủ động chọn vẫn độc lập. Âm lượng nhạc/radio riêng.
- Radio: icon FM → Thư viện radio, hoặc ⋯ → Âm lượng nhạc / radio & nguồn phát. Chọn Việt Nam hoặc Quốc tế, tải danh mục, lọc theo tên/từ khóa/thể loại dựa trên metadata nhà cung cấp. Mỗi kho tối đa 60 stream phù hợp trong kết quả tải; danh mục không phải toàn bộ đài thế giới. ♥ lưu yêu thích, nghe gần đây lưu 20 kênh đã phát thành công. Lưu cục bộ, không phát tự động khi tải trang. Không relay radio; quyền phát và khả năng phát thật cần kiểm tra.
- Thống kê: menu ⋯ → Thống kê giải lao. Đếm phiên hoàn thành (không tính khi dừng/đổi đồ uống/đổi thời lượng trước lúc kết thúc), giây đã nghỉ, số ngày, 7 ngày gần nhất theo giờ Việt Nam. LocalStorage, không đồng bộ thiết bị, có nút xóa.
- ↻ rót nước: làm đầy ly, không đổi đồng hồ; các lần nhấp tự động tiếp theo vẫn giữ nhịp 10 lần/phiên. Có thể còn nước khi hết giờ nếu đã rót thêm. Khi phiên kết thúc, dùng Nghỉ tiếp để bắt đầu mới.
- PWA: `manifest.webmanifest`, `sw.js`, icon 192/512. Mở HTTPS hoặc localhost, menu ⋯ → Cài ứng dụng; Safari iPhone dùng Chia sẻ → Thêm vào MH chính. Service worker lưu trang offline riêng không có cookie phiên, icon và manifest; không cache chat, SSE, bản tin, stream. Khi mất mạng và tải lại trang, dùng bản demo offline; khi có mạng tải lại để vào online. File HTML tải riêng không cài được PWA.
- `node pwa-test.cjs`: HTTP routes thật, mô phỏng service worker cache lifecycle; `python immersive-test.py`: giao diện, Web Audio, radio mock, serialize/restore LocalStorage qua storage shim. Không phải kiểm thử cài PWA trên thiết bị thật.
- Giữ nguyên 5 phòng, 2 đồ uống, các thời lượng, icon, chat nổi và đồng nghiệp ảo. Không thêm nội dung thuốc lá.

## V5.5.1 — Icon controls
- Thanh icon ngoài màn hình: nút chế độ (Normal / Zen / Office), nút đồ uống (Cà phê đen đá / Trà đá). Chọn đồ uống mới vẫn bắt đầu phiên mới như V5.5.
- Thoát Zen/Office bằng nút × (hoặc Escape; Zen còn có chạm đúp nền). Đồng hồ không reset khi đổi chế độ.
- Bỏ dòng chú thích AI trên header; giữ dấu ✦ trước tên, chú giải trong lịch sử chat và tùy chọn ẩn tin AI trong cài đặt.
- Không đổi dữ liệu lưu cục bộ; tăng phiên bản cache PWA để nhận giao diện mới.

### Radio mặc định (V5.5.1)
Cherry Radio Music 247 được ghim sẵn trong danh sách (kể cả demo HTML); ứng dụng thử phát khi mở trang. Nếu autoplay bị chặn, chạm nền hoặc ly lần đầu để bật. Có thể chọn kênh khác, nhạc hoặc dừng phát. Không tự bật lại sau khi đã dừng trong phiên trang. Radio cần Internet, danh mục mở rộng cần máy chủ. Nguồn stream HTTPS tham khảo: https://www.freqtrail.com/stations/VN (đường dẫn stream không kèm token tạm). Chưa xác nhận phát thật trong môi trường kiểm thử, và cần xác nhận quyền nhúng/phát trước khi công bố thương mại.

## V5.5.2 — Social Sharing
- Nút chia sẻ ở thanh icon: Facebook, Threads (mở trang soạn bài), Zalo/Messenger (bảng chia sẻ hệ điều hành hoặc sao chép), QR và ảnh check-in PNG 720×960. Không tự đăng bài.
- Link mời cố định về https://nghiti.onrender.com/?room=office (hoặc cafe/street/rain/quiet). QR tạo sẵn cho 5 phòng, không cần dịch vụ QR ngoài. Nếu đổi tên miền, cập nhật shareBase, SHARE_QR và các thẻ OG; link không tạo phòng riêng.
- Góp ý 1–5 sao, tối đa 500 ký tự, lưu bảng feedback trong data/reports.sqlite, không yêu cầu thông tin liên hệ. Giới hạn 3 yêu cầu/giờ/phiên, 50/giờ/IP; tự xóa sau 30 ngày. Đọc bằng SQLite: SELECT rating,text,datetime(time/1000,'unixepoch') FROM feedback ORDER BY time DESC; không có trang admin công khai. Render Free không đảm bảo lưu file lâu dài; sao lưu trước khi redeploy nếu có dữ liệu cần giữ. Có thể tải DB từ môi trường có quyền truy cập hoặc dùng persistent disk gói trả phí DATA_DIR=/var/data. 
- Cập nhật: upload toàn bộ file đã giải nén vào repository nghiti hiện tại, commit main; Build npm run build, Start npm start, giữ biến môi trường. Service worker cache đổi phiên bản; reload trang nếu còn giao diện cũ.
- Open Graph 1200×630 tại /og-cover.png. Facebook có thể giữ cache ảnh cũ; dùng Sharing Debugger để scrape lại sau deploy. Zalo/Messenger phụ thuộc ứng dụng đã cài và Web Share API; không đảm bảo đăng trực tiếp. Bản demo chỉ thử giao diện, không gửi góp ý thật. Chưa kiểm thử chia sẻ thực tế trên thiết bị hoặc stream FM.

## V5.5.4 — Bac Xiu & Guide (mục này thay thế hướng dẫn triển khai và autoplay cũ)

### A. Cập nhật máy chủ Render trước
1. Giải nén ZIP và upload toàn bộ nội dung (bao gồm `functions/`, `vendor/`, `assets/`, `engine/`) vào repository GitHub `nhatdangvan92/nghiti`, nhánh main. Không upload ZIP nguyên khối; package.json nằm ở gốc. Không cần tạo Render service mới. Nếu dùng giao diện GitHub upload, giữ đúng thư mục con, hoặc dùng GitHub Desktop để copy đè file vào repository rồi Commit/Push. Không xóa các file dữ liệu hoặc cấu hình bí mật. GitHub public không được chứa API key.
2. Render Auto Deploy (hoặc Manual Deploy → Deploy latest commit). Giữ Build Command `npm run build`, Start Command `npm start`, Health Check `/healthz`, Node 22 hiện tại, các biến môi trường cũ. Xác nhận log `NGHI TI V5.5.4` và URL https://nghiti.onrender.com/healthz trả JSON `{"ok":true}`. Đường dẫn cũ vẫn dùng được; vẫn có cold start nếu vào trực tiếp.
3. SQLite và chat RAM có thể mất khi redeploy/gói Free; sao lưu dữ liệu cần giữ trước khi cập nhật nếu có phương thức truy cập. Không có migrate dữ liệu giữa hai origin trình duyệt; cài đặt local, thống kê, PWA cũ sẽ không tự chuyển sang domain mới. Chat online hai domain vẫn dùng chung backend/phòng.

### B. Tạo Cloudflare Pages (chỉ làm một lần)
- Mở https://dash.cloudflare.com/ → Workers & Pages (hoặc Compute & AI → Workers & Pages) → Create application → chọn Pages → Connect to Git / Import existing Git repository. Chọn GitHub repository `nhatdangvan92/nghiti`. Có thể cần cấp quyền cho Cloudflare Pages trên GitHub. Chọn **Pages**, không phải Worker thông thường, và **Git integration**, không phải upload file tĩnh vì cần Functions.
- Project name: `nghiti-break` (đề xuất, chưa xác nhận còn trống); production branch `main`; framework preset None; root directory để mặc định; build command `npm run build:pages`; build output directory `dist`.
- Build environment variables: `NODE_VERSION=22.22.0` (hoặc Node 22 LTS đang hỗ trợ) và `PUBLIC_SITE_URL=https://nghiti-break.pages.dev/`. Nếu tên dự án khác hoặc Cloudflare cấp domain khác, điền chính xác URL HTTPS production được cấp (không dùng URL preview dạng hash; có thể cập nhật rồi redeploy). `PUBLIC_SITE_URL` là biến build, không phải secret. Các link mời, QR, ảnh check-in và metadata OG dùng địa chỉ này; QR được dựng khi build, không gọi API QR bên ngoài.
- Pages Functions runtime variable: `RENDER_BACKEND_URL=https://nghiti.onrender.com` (mặc định mã đã có, có thể bỏ qua nếu đúng URL). Không đưa khóa OpenAI hoặc biến bí mật của Render vào Pages. Chỉ `/api/*` đi qua Function; static HTML/PNG/manifest không đi qua Render. Function chuyển tiếp SSE streaming, cookie phiên, kiểm tra origin, giới hạn kích thước POST; không cache API và không làm proxy radio.
- Deploy. Mở URL production Cloudflare đã cấp, kiểm tra drink/timer, nhấn Bắt đầu nghỉ tí nếu radio bị chặn, kiểm tra chat bằng hai thiết bị, góp ý, link mời và QR. Nếu backend đang ngủ, UI vẫn có thể tải và chạy, chat báo đang kết nối và tự thử lại. Nếu API lỗi, kiểm tra Render logs và Pages Functions logs. Không có bảo đảm 100% uptime; quota Pages Functions/Workers Free và Render Free vẫn áp dụng.
- Tùy chọn: sau khi xác nhận URL Cloudflare hoạt động đúng, thêm `PUBLIC_SITE_URL` vào Render Environment với cùng URL production Cloudflare, redeploy để link mời từ trang Render cũng dẫn sang Cloudflare. Không bắt buộc. Chỉ dùng URL Render cũ làm fallback, ưu tiên chia sẻ URL Cloudflare mới. Có thể dừng UptimeRobot nếu chỉ dùng để giữ server thức; không cần ping liên tục để giao diện tĩnh mở được. Giữ monitor nếu muốn giám sát thật.

### C. Radio
- Tự thử phát Cherry Radio Music 247 (hoặc đài đã nghe thành công lần gần nhất) khi vào trang. Nếu trình duyệt từ chối `play()` bằng NotAllowedError, hiển thị màn hình chào, đồng hồ tạm dừng. Nút Bắt đầu nghỉ tí gọi phát ngay trong thao tác chạm; nút Vào không bật radio cho phép bỏ qua. Nếu nguồn stream lỗi thì vẫn vào được trang, trạng thái mời chọn lại FM.
- Nhớ lựa chọn radio bật/tắt, đài nghe thành công và âm lượng trên cùng tên miền. Nút dừng, lựa chọn vào không bật radio, hoặc chọn nhạc tự tạo sẽ tắt tự động phát radio cho lần tải tiếp theo; chọn lại đài để bật lại. Giữ cơ chế dừng radio khi tab ẩn. Không vượt qua chính sách trình duyệt hoặc đảm bảo radio phát thật trên mọi thiết bị; radio cần Internet và nguồn phát còn hoạt động.

### D. Kiểm thử và giới hạn
- `npm test`, `node session-test.cjs`, `node pwa-test.cjs`, `node sharing-test.cjs`, `node feed-test.cjs`, `node bot-server-test.cjs`, `node pages-test.cjs`; `python cherry-test.py`, `python media-test.py`, `python sharing-ui-test.py`, `python immersive-test.py`, `python ui-test.py`, `python instant-ui-test.py` (Playwright/Chromium). Dùng `npm run build` và `npm run build:pages` trước khi chạy. Proxy test dùng backend localhost thật và giả lập request Cloudflare; không phải deploy Cloudflare thật. Các bài test radio mock phát thành công/lỗi/chặn, không xác nhận âm thanh stream thật. `TEST-LOG.txt` ghi kết quả và giới hạn.
- Không cam kết khả năng chịu tải đông; giới hạn IP backend có thể dùng chung qua proxy; giám sát và tinh chỉnh nếu thực tế chặn nhiều người. Cần kiểm tra thật trên Safari/iOS, Zalo/Facebook in-app, bản PWA, link social, và khả năng tương thích SSE/cookie Cloudflare trước khi quảng bá rộng. Quyền nhúng stream/RSS, điều khoản nguồn dữ liệu, moderation, lưu trữ lâu dài vẫn như bản cũ.
- Tài liệu chính thức: https://developers.cloudflare.com/pages/get-started/git-integration/ ; https://developers.cloudflare.com/pages/functions/routing/ ; https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay
- QR engine: QRCode for JavaScript (Kazuhiko Arase) được đóng gói từ qrcode-terminal 0.12.0; license trong vendor/qrcode. Không cần cài dependency ngoài để build.

## V5.5.4.1 — Gợi ý giữa màn hình
Gợi ý cục bộ tách riêng khỏi chat, chữ Georgia/serif nghiêng vàng kem, trôi từ dưới lên theo trục giữa trong 9 giây, lần lượt 5 mẹo, cách nhau 12,5 giây. Không hiện trong Zen, Office, phòng im lặng hoặc lúc nhập chat/mở hộp thoại. Không gửi mẹo lên máy chủ. Tôn trọng chế độ giảm chuyển động. Giữ tên miền và cấu hình Render hiện tại.

### V5.6.2 – Icon Rail
- Chuyện phiếm, Cụng ly, Hộp thư: ba icon dọc ngay dưới nút chọn thời gian góc phải; chuông thông báo ở thanh dưới.
- Gợi ý và chủ đề ngày dùng system-ui, -apple-system, sans-serif giống chat, không dùng Georgia; giữ cỡ nhỏ/độ mờ của gợi ý và hiệu ứng từ dưới lên.
- Giữ nguyên cấu hình Render, Turso và tên miền. Upload toàn bộ source, commit và kiểm tra Auto-Deploy. Cache PWA đã đổi phiên bản.


## V5.6.3 – Contextual Chat
Xem [HUONG-DAN-V5.6.3.md](HUONG-DAN-V5.6.3.md) để cấu hình AI, giới hạn yêu cầu và kiểm thử.

## V5.7 – Growth & Viral
35 trang nội dung tiếng Việt, sitemap 39 URL, OG riêng, thống kê nội bộ có đồng ý, Google Analytics 4 tùy chọn, Admin Basic Auth, referral, chia sẻ câu hỏi và bài/thư theo quyền công khai của tác giả. Không đổi giao diện giải lao chính. Xem [HUONG-DAN-V5.7.md](HUONG-DAN-V5.7.md) để cập nhật dịch vụ Render hiện có, bật Admin, Search Console, GA và kiểm tra quyền riêng tư. Chưa deploy production; mọi số liệu trong screenshot là kiểm thử.
