---
name: yt-dlp
description: Kiểm tra và tải video tham khảo được phép tải từ URL nguồn bằng yt-dlp; lưu vào thư mục tham chiếu riêng để phân tích style hoặc dựng storyboard.
---

# yt-dlp

Skill cục bộ, tham chiếu [yt-dlp upstream](https://github.com/yt-dlp/yt-dlp).

## Trên máy này (cài 2026-12-03)

yt-dlp được cài từ PyPI (bản chính thức) vào `<ROOT>/tools/runtime/yt-dlp`, **không** nằm trên PATH. Chạy bằng Python với `PYTHONPATH`:

```bash
export PYTHONPATH="<ROOT>/tools/runtime/yt-dlp"
python -m yt_dlp --version
python -m yt_dlp --no-playlist --no-overwrites --ffmpeg-location "<ROOT>/tools/runtime/bin" \
  -P "<ROOT>/references" -o "%(extractor)s-%(id)s.%(ext)s" -- "URL"
```
```powershell
$env:PYTHONPATH = "<ROOT>\tools\runtime\yt-dlp"; python -m yt_dlp --no-playlist --no-overwrites --ffmpeg-location "<ROOT>\tools\runtime\bin" -P "<ROOT>\references" -o "%(extractor)s-%(id)s.%(ext)s" -- "URL"
```
- Reel Instagram công khai tải được không cần đăng nhập (đã thử 2026-12-03); không đưa cookie hay tài khoản vào lệnh.
- Cập nhật: `python -m pip install --upgrade --target "<ROOT>/tools/runtime/yt-dlp" yt-dlp`.

## Quy trình

1. Chỉ xử lý URL người dùng chỉ định và nội dung có quyền tải; không vượt DRM, giới hạn truy cập hay đưa cookie/tài khoản vào lệnh mặc định. Nếu chưa rõ phạm vi cấp quyền, xác nhận trước.
2. Xác minh `python -m yt_dlp --version` (với `PYTHONPATH` ở trên) và FFmpeg nếu cần ghép audio/video. Nếu binary thiếu, báo thiếu; không chạy script cài đặt từ URL không rõ nguồn.
3. Xem định dạng trước với `yt-dlp --no-playlist -F -- "URL"`. Truyền URL dưới dạng đối số literal; không nội suy URL vào câu lệnh shell tùy ý.
4. Tải một video vào thư mục riêng với `yt-dlp --no-playlist --no-overwrites -P "references" -o "%(extractor)s-%(id)s.%(ext)s" -- "URL"`. Chỉ chỉ định chất lượng/format đặc biệt khi cần. Nếu FFmpeg không có, chọn một định dạng đã chứa cả hình lẫn tiếng nếu nguồn cung cấp.
5. `references/` chỉ là hộp chờ. Khi video đã được phân tích thành một style, chuyển nó sang `styles/<tên-style>/refs/` (xem `CLAUDE.md` ở gốc dự án). Ghi nhận URL, file, thời lượng và thông số bằng FFmpeg. Dùng footage tham chiếu để phân tích, không mặc định có quyền đưa nguyên footage, nhạc hoặc logo vào video xuất.
