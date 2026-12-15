# Card FX: 17 hiệu ứng trên talking head (phân tích)

**Nguồn:** `refs/ref-1.mp4`, Instagram reel `DfgiBYTIUmV`, tải bằng yt-dlp ngày 2026-12-04. 1080×1920, 30 fps, 24,9 s.
Ảnh phân tích: `analysis/sheet_01..04.png` (4 khung/giây), `analysis/stills-*.png` (mỗi hiệu ứng một khung).
**Bản thử:** `projects/effects17-test/Effects17-TalkingHead-Test.mp4` (17 hiệu ứng dựng lại trên 17 đoạn của một video talking head).

## Khung chung của video tham khảo
- Trang sáng có **lưới vuông** mờ; tiêu đề 2 dòng ở trên (số màu xanh + một chữ serif nghiêng).
- **Danh sách 17 hiệu ứng** 2 cột dưới tiêu đề: mục đang chạy có khung xanh, mục đã qua có dấu ✓.
- **Thẻ video** bo góc ở giữa, có huy hiệu `NN/17` trên-trái, **viên thuốc xanh** ghi tên hiệu ứng ở mép dưới, avatar tròn góc phải dưới.
- Mỗi hiệu ứng dài khoảng **1,2 s** trong video gốc; chuyển cảnh bằng **mờ + mờ dần** (blur dissolve) khoảng 0,25 s.
- Cuối video: thẻ danh sách đầy đủ + chữ chạy từng từ kêu gọi comment.

## 17 hiệu ứng và cách dựng lại

Host phải **tách nền** cho 10/17 hiệu ứng. Video nguồn nền trắng, nên RVM cục bộ (`tools/runtime/rvm`) cho viền sạch.

| # | Tên | Video gốc làm gì | Cách dựng lại (HyperFrames) | Cần tách nền |
|---|---|---|---|---|
| 01 | Orbit (Quỹ đạo) | Thẻ nghiêng 3D, vòng elip nét đứt, icon bay vòng quanh, đi ra sau thẻ khi ở nửa trên | `transformPerspective` + rotationY lắc; vị trí icon tính theo góc mỗi khung; z-index đổi theo sin(góc); elip vẽ 2 nửa (sau/trước thẻ) | không |
| 02 | Couch wall (Tường tranh) | Nền trắng biến thành tường có khung tranh | Nền tường + 4 khung tranh bật vào (back.out), lưng sofa trồi lên, host cut-out ở trên | có |
| 03 | UI world | Video co vào một ô trong giao diện chat, file được thả, gõ lệnh, nút gửi | Video thu nhỏ vào ô (scale .47), dropzone + chip file, gõ chữ từng ký tự, chip ✓ hiện lần lượt | không |
| 04 | Frame break (Phá khung) | Khung thu nhỏ lại, đầu và vai host "trồi" ra ngoài khung | `clip-path: inset()` của video co lại; bản cut-out chỉ cắt cạnh dưới nên phần người tràn ra ngoài; viền khung là SVG rect cùng nhịp; 2 vết nứt ở mép trên | có |
| 05 | Digital zoom (Zoom số) | Giao diện máy quay (REC, góc ngắm), ô vàng khoá mặt, zoom nhảy 1.5× → 2.3× | Zoom theo bậc vào tâm mặt, nhoè 0,08 s mỗi lần nhảy, ô vàng co lại trước mỗi lần, số × đổi theo | không |
| 06 | Phone mock-up | Video vào trong điện thoại nghiêng 3D có UI mạng xã hội | Điện thoại từ scale 2 (lấp đầy thẻ) về 1 và nghiêng; thanh tim/bình luận; tim bay lên | không |
| 07 | Checklist | Thẻ kính tối, gạch từng việc theo lời | Thẻ `backdrop-filter`, mỗi mục ✓ đúng chữ được nói, gạch ngang, thanh tiến độ | không |
| 08 | Headline wall (Tường báo) | Nền tường dán mẩu báo có đinh ghim | Mẩu báo đập vào (scale 1.7→1, power4) đúng chữ, thẻ rung nhẹ | có |
| 09 | Zoom-through cut | Zoom xuyên vào mặt đến nhoè hẳn, chữ CUT, sang cảnh sau | Đẩy chậm rồi scale 5 + blur 28 px; chữ CUT bật vào; cảnh sau vào từ scale 1.3 + nhoè | không |
| 10 | Chart grow | Thẻ số liệu đếm lên + biểu đồ mọc | Số đếm 0 → 100K+ (power2.out), cột mọc so le, đường vẽ dần, nhãn ▲ | không |
| 11 | Pull-back reveal | Lùi máy để thấy video nằm trong phần mềm dựng có timeline | Video co vào ô preview; thanh trên, timeline 3 track mọc ra, đầu phát chạy, chip "Rendering" | không |
| 12 | Green screen (Phông xanh) | Nền xanh lá rồi thay nền | Nền xanh quét xuống, đến chữ "space" thì nền vũ trụ quét vào; cá mập rơi; chip đổi nhãn | có |
| 13 | Paper cut (Giấy cắt) | Nền giấy kraft, host như hình cắt dán viền trắng, băng keo | Viền trắng ~11 px nướng sẵn bằng ffmpeg (dilation); đập vào kiểu stop-motion `steps(3)`; lắc 6 khung/giây | có (+ viền) |
| 14 | Doodle boil (Nét vẽ rung) | Nền xám, host viền trắng, nét vẽ tay (vương miện, tim, sao, mũi tên) rung | Nét SVG vẽ dần (dashoffset) theo lời; "boil" = `feTurbulence` đổi seed mỗi 0,1 s | có (+ viền) |
| 15 | Vertigo | Đường hầm khung dây xanh lao tới trong khi người giữ cỡ | Hình chữ nhật lồng nhau tính mỗi khung (vô tận), 4 đường chéo về điểm tụ sau ngực; host thu nhỏ ngược (dolly zoom) | có |
| 16 | Cover story (Bìa tạp chí) | Bìa tạp chí, tên báo đỏ khổng lồ nằm **sau** đầu | Chữ tên báo rơi từng chữ, đặt dưới lớp cut-out nên đầu che chữ; số 17, dòng bìa, dải đen + mã vạch | có |
| 17 | Glass type (Chữ kính) | Nền gradient, tấm kính và chữ viền trong suốt nằm sau người | Gradient xanh–tím–hồng, đốm màu trôi, tấm kính `backdrop-filter`, chữ viền trắng nằm sau cut-out | có |

## Quy tắc rút ra để dùng lại
1. **Hiệu ứng ăn theo lời:** mỗi chuyển động khoá vào một chữ (lấy mốc từ whisper `-ml 1 -sow`). Ví dụ checklist ✓ đúng lúc nói "pacing / editing / coloring / lighting".
2. **Ba lớp chiều sâu:** nền → chữ/đồ hoạ "sau người" → host cut-out → chữ/đồ hoạ "trước người". Đặt chữ lớn ở lớp giữa tạo cảm giác 3D rẻ mà đẹp.
3. **Vào hiệu ứng:** giữ 0,25–0,35 s hình gốc rồi mới đổi nền, để người xem thấy "phép biến hình".
4. **Chuyển cảnh:** blur dissolve ngắn; riêng zoom-through thì cảnh sau vào từ zoom ngược.
5. Màu: xanh `#2f6bff` duy nhất cho UI, xanh lá cho ✓; nền trang gần trắng.

## Ghi chú kỹ thuật
- Tách nền: `projects/effects17-test/tools/prep.py` (RVM, ~0,1 s/khung trên CPU), xuất VP9 có alpha.
- Viền sticker: `tools/post.py` (alphaextract → dilation ×11 → nền trắng → overlay).
- Mốc chữ: `work/words.srt`; mốc khoá từng hiệu ứng ở `tools/keys.json`.
- Đã thành skill: `.claude/skills/my-style-card-fx/` (`tools/fx.py`, `tools/fxlib.py`). Sửa effect ở đó; file này chỉ là nghiên cứu.
