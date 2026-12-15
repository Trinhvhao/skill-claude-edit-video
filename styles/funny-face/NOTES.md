# Funny Face: ghi chú

Nguồn: ý tưởng riêng của người dùng, không có video tham khảo (2026-12-03). Họ muốn mặt mình nhảy nhót, bị đánh đập kiểu hoạt hình và bị đá văng sang cảnh khác, dùng cú đá làm chuyển cảnh.

Quá trình:
1. **Bản thử 1:** tiếng hiệu ứng tự tổng hợp bằng ffmpeg. Người dùng chê: "sound effect nghe chưa đã".
2. **Bản thử 2:** thay bằng tiếng hoạt hình thật từ Openverse/Freesound (chỉ lấy CC0 và CC BY), chồng thêm lớp bass dưới mỗi cú đánh. Người dùng duyệt: "Đã rồi".

Bài học khi làm:
- Đặt prop emoji phải xem bằng snapshot. Lần đầu búa đập vào giữa mặt thay vì đỉnh đầu.
- Màn quét toàn khung phải nằm cùng lớp với cái đầu. Nếu không, đầu bay đến đâu sẽ bị màn quét che mất.
- Tiếng tải về thường có khoảng lặng ở đầu. Phải cắt sao cho điểm đập nằm đúng giây 0, rồi kiểm tra dạng sóng của bản render.
- Chưa có nhạc nền: công cụ không tìm được bài miễn phí nào hợp kiểu hài.

Bản thử: `projects/funny-face-test/`. Skill: `.claude/skills/my-style-funny-face/`.

3. **Mở rộng 12 hiệu ứng (2026-12-03):** người dùng muốn đa dạng hơn, thêm kiểu dễ thương ("bóp mặt, thả tim, yêu, hôn"), chỉ thêm khi họ yêu cầu, và tiếng nhỏ lại. `add_gags.py` giờ có kick, spin, bonk, punch, anvil, squeeze, hearts, love-eyes, kiss, shock, peek, dance. Âm lượng tổng mặc định là 0.45 (khoảng −22 LUFS, nhỏ hơn bản cũ khoảng 12 dB). Tiếng mới lấy từ Openverse: kiss, squeak, twinkle, party-horn, surprise, thud, spin. Bản mẫu: `projects/gag-catalog/Gag-Catalog-12.mp4`.
