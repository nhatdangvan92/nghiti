# NGHỈ TÍ V5.6.3 – Contextual Chat

## Cập nhật Render hiện tại
1. Giải nén ZIP, upload toàn bộ nội dung vào repository nghiti hiện tại, giữ cấu trúc thư mục.
2. Commit `Update V5.6.3 Contextual Chat`. Render Auto-Deploy sẽ build `npm run build`, start `npm start`.
3. Giữ nguyên tên miền https://nghiti.onrender.com và biến Turso nếu đã cấu hình.

## Biến môi trường (Render > nghiti > Environment)
- `ENABLE_BOT=1`: bật đồng nghiệp ảo, bản tin và lệnh chat.
- `ENABLE_CHAT_AI=1`: bật phản hồi hội thoại (mặc định bật khi bot bật).
- `OPENAI_API_KEY`: API key của tài khoản API riêng, chỉ lưu ở Render, KHÔNG đưa lên GitHub.
- `OPENAI_MODEL`: ID model Responses API khả dụng trên tài khoản API của bạn. Nếu chưa có key/model thì dùng kịch bản theo ngữ cảnh.
- `AI_DAILY_LIMIT=100`: tối đa 100 yêu cầu API hội thoại mỗi ngày UTC trên mỗi tiến trình. Bộ đếm RAM có thể reset khi restart. Lời chào AI cũ có giới hạn riêng. Không phải hạn mức chi phí tuyệt đối; đặt ngân sách/giới hạn sử dụng tại nhà cung cấp.
- `ENABLE_CHAT_AI=0`: tắt phản hồi tin chat tự động; vẫn giữ lệnh/bản tin khi ENABLE_BOT bật.
- `ENABLE_BOT=0`: tắt toàn bộ bot máy chủ.

Không cần mua API để triển khai. ChatGPT Plus không bao gồm phí API. API thật và model cụ thể chưa được kiểm thử trong môi trường này.

## Cơ chế
- AI có biệt danh ổn định theo phòng, phong cách khác nhau, dấu ✦ và chú thích rõ trong màn hình chào, trang giới thiệu, lịch sử và ô chat.
- Tùy chọn trong Cài đặt: hiện đồng nghiệp ảo và cho phép AI xử lý tin chat của tôi. Tắt thì ẩn bot và không đưa tin mới của bạn vào ngữ cảnh phản hồi. Tin đã gửi trước khi tắt có thể còn trong ngữ cảnh giới hạn.
- Gửi tối đa 6 tin ngữ cảnh gần đây có cho phép xử lý AI, không gửi biệt danh, cookie, mã phiên hay thông tin tài khoản. Bộ lọc PII sơ bộ không bảo đảm phát hiện mọi thông tin riêng tư; không gửi thông tin cá nhân trong chat công khai.
- Độ trễ ngẫu nhiên 3–12 giây trước khi bắt đầu tạo phản hồi, thời gian API có thể cộng thêm tối đa khoảng 8 giây. Không trả lời tin cũ khi đã có tin người thật mới hơn. Không trả lời bot khác.
- 1 người: tối đa mỗi 12 giây; 2–3: xác suất 65%, tối thiểu 25 giây; 4–5: 28%, tối thiểu 45 giây; 6–10: chỉ hoạt động khi phòng im lặng ít nhất 4 phút; hơn 10 hoặc phòng im lặng: không chủ động tương tác. Lệnh /bot /thoitiet /tintuc riêng vẫn hoạt động theo cơ chế cũ nếu bật bot.
- Không tính AI vào số người online, không giả lập cụng ly, thư hay thả tim. Không bịa danh tính người thật; câu hỏi về AI được trả lời bằng thông tin nhận diện.
- Khi API lỗi hoặc vượt hạn mức, dùng phản hồi kịch bản tiếng Việt theo chủ đề gần nhất. Không giả định fallback hiểu mọi nội dung.

## Kiểm thử
`npm run test:ai` kiểm thử logic với API giả lập và HTTP/SSE thật cục bộ. `npm test`, `npm run test:social`, `node bot-server-test.cjs`, `node pages-test.cjs`, `node session-test.cjs`, `node pwa-test.cjs`, `python ai-ui-test.py` (cần Playwright và Chromium).
