# skill-claude-edit-video

Bộ skill để AI agent (Claude Code, Codex, Antigravity) dựng reel dọc 9:16 tiếng Việt, render hoàn toàn bằng HyperFrames chạy local (miễn phí).

## Có gì trong repo

| Thư mục / file | Nội dung |
|---|---|
| `CLAUDE.md` | Quy ước workspace: chuẩn xuất (1080×1920, 30 fps, −14 LUFS), safe zone, bảng chọn kiểu |
| `.claude/skills/my-style-*` | 6 kiểu dựng: Paper Host, UI Grid, Pixel Mosaic, Card FX, Funny Face, Split Host |
| `.claude/skills/` (còn lại) | Skill nền: `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `ffmpeg-skill`, `whisper-cpp`, `yt-dlp`, `media-use`, `footage-director`, `slideshow`, `style-sampling`, `reverse-any-video`, `remotion-to-hyperframes`, `figma` |
| `styles/<kiểu>/*.md` | Ghi chú nghiên cứu đằng sau từng kiểu |
| `library/manifest.csv`, `library/brand/BRAND.md` | Mẫu danh mục footage và brand kit (chỉ phần chữ) |

## Cách dùng

1. Clone repo thành thư mục làm việc của bạn (đây chính là `<ROOT>`: nơi có `CLAUDE.md` và `.claude/skills`).
2. Mở thư mục đó bằng agent. Skill được nạp từ `.claude/skills/`.
3. Chuẩn bị phần không nằm trong repo (xem dưới), rồi nhờ agent làm video theo kiểu muốn dùng.

Trong skill và ghi chú, `<ROOT>` là thư mục gốc workspace. Không có đường dẫn ổ đĩa cứng.

## Không nằm trong repo (tự chuẩn bị)

- `tools/runtime/`: ffmpeg/ffprobe (`tools/runtime/bin`), whisper.cpp + model, yt-dlp, runtime tách nền (`matting-runtime`, `rvm`). Skill đọc ở đúng các đường dẫn này.
- `library/`: footage, nhạc, logo, ảnh host của bạn. Skill `my-style-*` có sẵn ảnh/âm thanh mẫu trong `template/`.
- `styles/*/refs`, `projects/`, `references/`: video tham chiếu và video đã dựng.
- `sample.mp4`, `sheet.png` của từng kiểu (nặng, chỉ để xem trước).

## Giấy phép

Các skill nền như `hyperframes` và `ffmpeg-skill` có nguồn và giấy phép riêng (xem file `LICENSE` trong thư mục skill, nếu có). Skill `my-style-*` và ghi chú trong `styles/` là của tác giả repo.
