# Tham chiếu: talking head chia đôi + ảnh web

| File | Nguồn | Ngày lấy | Nội dung | Thông số | Phân tích |
|---|---|---|---|---|---|
| `ref-1.mp4` | Instagram (tải qua SaveInta, file gốc `SaveInta.com_AQN2X264…mp4`) | 2026-12-03 | 5 plugin miễn phí giúp Claude thiết kế web, tiếng Anh | 720×1280, 30 fps, 42,8 s | [../ANALYSIS.md](../ANALYSIS.md), [../analysis/](../analysis/) |
| `ref-2.mp4` | Instagram (tải qua SaveInta, file gốc `SaveInta.com_AQNAGOKL…mp4`), creator Việt | 2026-12-03 | Giới thiệu 1 công cụ (DeepSeek Harness), tiếng Việt | 720×1280, 30 fps, 38,3 s | [../ANALYSIS.md#ref-2](../ANALYSIS.md#ref-2), [../analysis/ref-2/](../analysis/ref-2/) |
| `ref-3.mp4` | https://www.instagram.com/reel/DgfV2JvyD1A/ (tải bằng yt-dlp), cùng creator ref-2 | 2026-12-03 | Bản tiếng Việt của ref-1 (5 plugin thiết kế cho Claude) | 1080×1920, 60 fps, 48,7 s | [../ANALYSIS.md#ref-3](../ANALYSIS.md#ref-3), [../analysis/ref-3/](../analysis/ref-3/) |

## Thêm video mới

1. Thả video vào `references/` (inbox) hoặc gửi link cho Claude.
2. Claude đặt tên tiếp theo (`ref-2.mp4`, `ref-3.mp4`…), chuyển vào đây và thêm một dòng vào bảng trên.
3. Phân tích giống ref-1, đặt trong `../analysis/ref-<n>/`: probe, điểm cắt, contact sheet, transcript whisper từng từ, âm lượng.
4. Điền cột mới vào bảng "Cần kiểm chứng" ở cuối [../WORKFLOW.md](../WORKFLOW.md).
5. Khi đủ 3–5 ref: rút thành skill `my-style-<look>` trong `.claude/skills/`, thêm vào bảng Saved styles trong `CLAUDE.md`.

Chỉ dùng để tham khảo. Không đưa footage, logo, handle hay lời thoại của các video này vào video của kênh.
