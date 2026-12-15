# Quy trình làm video: talking head chia đôi + ảnh web (bản nháp, trước khi thành skill)

Trạng thái: **đã rút thành skill `my-style-split-host`** (2026-12-04). Thêm ref mới thì cập nhật bảng cuối file rồi chỉnh skill.
Phân tích chi tiết ref-1: [ANALYSIS.md](ANALYSIS.md). Danh sách tham chiếu: [refs/README.md](refs/README.md).

## 0. Khuôn video (theo ref-1)

| Đoạn | Thời lượng | Bố cục | Tham chiếu ref-1 |
|---|---|---|---|
| Hook | ~2,5 s | Chia đôi: tiêu đề 2 dòng (dòng 2 nền xanh) + ảnh web trên, host dưới | 0,0–2,6 s |
| Punch | ~1 s | Full mặt host, caption trắng, số "N" khung xanh | 2,6–3,7 s |
| N mục | ~6–7 s/mục | "Mục số N" + dãy ô 1…N → tên công cụ → ảnh web cuộn; xen kẽ (a) ảnh + host, (b) chỉ ảnh phóng to | 3,7–39,3 s |
| CTA | ~3,5 s | Full mặt, "comment `TỪ KHÓA`" (chữ viết tay + khung xanh) | 39,3–42,8 s |

Tổng dưới 45 s. Đổi hình ~2 s một lần, cắt cứng theo câu.

Biến thể từ ref-2: **giới thiệu 1 công cụ** (tin mới → con số GitHub → khác gì → sơ đồ giải thích → tính năng → "miễn phí, mã nguồn mở" → CTA), không có tracker mục, nhiều đoạn chỉ có đồ họa.

## 1. Tìm chủ đề và thông tin (Claude tự làm được)

1. Chọn chủ đề dạng danh sách: "N công cụ/repo/plugin miễn phí để …".
2. Tìm trên web, GitHub: tên, mô tả một dòng, **một con số thật** cho mỗi mục (số sao, số người dùng, số component…). Ghi nguồn và ngày lấy số vào `projects/<slug>/sources.md`.
3. Mỗi mục cần: tên, con số, lợi ích (1 câu), một hình minh họa rõ nhất (trang chủ, trang GitHub, gallery, demo).

## 2. Kịch bản

- Hook: một câu khẳng định lợi ích lớn + "chỉ cần N …".
- Mỗi mục 2–3 câu: "Thứ [k] là [Tên], [con số], giúp bạn [lợi ích]".
- CTA: "Muốn nhận đủ N cái, comment `[TỪ KHÓA]` mình gửi link".
- Nhịp nói ~2,7 từ/giây, câu ngắn. Đánh dấu sẵn **từ khóa** (số, tên, từ nhấn) để đóng khung xanh.

## 3. Quay A-roll (host)

- Điện thoại dọc, ngang tầm mắt, phông trơn (xám), đèn mềm chéo 45°, áo trơn tối màu.
- Mic để bàn lọt khung là được (ref-1 có mic trong khung). Nói nhanh, nhiều cử chỉ tay.
- Chừa khoảng trống trên đầu: khi đặt vào khung nửa dưới, mặt nằm ở khoảng 65–80 % chiều cao canvas.

## 4. B-roll (minh họa)

- Tự chụp/quay màn hình trang của từng công cụ (không lấy từ video tham khảo). Ảnh chụp dài cả trang để cuộn trong lúc dựng.
- Đánh dấu vùng chứa con số cần tô xanh (vd. số sao GitHub).
- Lưu theo `footage-director`: `projects/<slug>/footage/broll/mục-<k>-*.png`.

## 4b. Claude tự lấy minh họa thật (đã chạy thử 2026-12-03, `projects/demo-split-host-whisper/`)

| Loại | Cách làm | Công cụ |
|---|---|---|
| Số liệu thật | `gh api repos/<owner>/<repo>` → số sao, fork, license, mô tả; ghi vào `facts.json` | GitHub CLI |
| Ảnh chụp trang | Mở trang trong Chromium headless 1280×860, DPR 1,5, theme sáng; chụp; lưu toạ độ phần tử (nút Star…) để vẽ khung xanh đúng chỗ | `scripts/capture.mjs` (puppeteer-core có sẵn trong cache của HyperFrames + Chromium của Playwright) |
| Quay cuộn trang | Chụp **từng khung**: mỗi khung đặt `scrollTo` theo đường cong ease rồi chụp, ghép 30 fps bằng ffmpeg → mượt, lặp lại được | như trên |
| Quay thao tác thật | Chèn con trỏ nhìn thấy được, rê chuột thật tới nút, bấm thật, chờ trang mới (GitHub chuyển trang kiểu SPA: chờ URL đổi), chụp từng khung | như trên |
| Chạy lệnh thật | Chạy lệnh trên máy, lưu output và thời gian; dựng lại cửa sổ terminal bằng HTML với đúng output đó (gõ lệnh → kết quả) | shell + HyperFrames |

Lưu ý: `page.screencast()` của puppeteer bị giật và mất khung sau khi bấm, nên không dùng. Trang cần đăng nhập (Instagram, X…) thì không tự lấy; trang công khai của chính công cụ thì được. Ghi nguồn ở góc video.

## 5. Xử lý tiếng và transcript

1. Cắt khoảng lặng > 0,3 s (`ffmpeg-skill`, silence removal). Ref-1 không còn khoảng lặng nào.
2. Lấy audio 16 kHz mono → `whisper-cpp` model small, `-l vi -ml 1 -oj` để có mốc **từng từ**.
3. Soát chính tả tên riêng, số.

## 6. Dựng bằng HyperFrames (canvas 1080×1920)

| Lớp | Thông số (ước theo ref-1) |
|---|---|
| Nền | Giấy trắng ngà, lưới mảnh, thước có số ở lề, vài cung tròn mờ; đứng yên |
| Host | Khung chữ nhật ~80 % ngang, từ ~60 % H tràn xuống mép dưới; **khung chọn Figma**: viền xanh 2 px + 8 ô vuông |
| Ảnh web | Nửa trên (~12–50 % H), bo góc, bóng mềm, thanh trình duyệt; cuộn chậm GSAP; khi "chỉ ảnh" thì phóng to giữa khung |
| Caption | **1 từ/lần**, sans hình học đậm (Inter Tight / Satoshi Bold), đen, ~50–55 % H. Từ khóa: chữ trắng trên khung xanh bo góc `≈ #1f8bff`. Cảnh full mặt: chữ trắng có bóng |
| Thẻ mục | "Mục số **k**" (k xanh) + N ô số: hiện tại xanh, đã qua đen, chưa tới xám; số đếm lên khi sang mục |
| Chuyển cảnh | Cắt cứng; punch-in nhẹ ở cảnh full mặt |
| Brand kênh | Theo `library/brand/BRAND.md` (avatar, tên Trinh Hao IT) nếu muốn |

Có thể dùng lại caption, khung chọn xanh, tracker từ `my-style-ui-grid`.

## 7. Âm thanh và xuất

- Nhạc nền rất nhỏ chạy suốt (nền âm ~ −46 dB), giọng nén chặt, chuẩn **−14 LUFS**.
- Có thể thêm "pop" nhẹ khi khung xanh bật (chưa chắc ref-1 có).
- Render bằng `plugin-cli.mjs render`, kiểm tra khung bằng snapshot.

## Cần kiểm chứng khi có thêm tham chiếu

Ghi số đo của mỗi ref mới vào bảng; điểm nào giống nhau ở đa số ref thì đưa vào skill như quy tắc, điểm khác thì thành tùy chọn.

| Hạng mục | ref-1 | ref-2 | ref-3 |
|---|---|---|---|
| Thời lượng | 42,8 s | 38,3 s | 48,7 s (1080×1920, 60 fps) |
| Số mục | 5 | 1 công cụ (không phải danh sách) | 5 (bản dịch kịch bản ref-1) |
| Cắt / thời lượng cảnh TB | 18 / ~2,3 s | 11 / ~3,2 s | 22 / ~2,1 s |
| Tốc độ nói | ~2,7 từ/s (tiếng Anh) | ~5,0 tiếng/s (tiếng Việt, ~190 tiếng), nói ngay từ đầu | ~4,6 tiếng/s |
| Âm lượng | −14,3 LUFS | −14,0 LUFS | −14,1 LUFS |
| Caption | 1 từ/lần, từ khóa khung xanh | 1 từ/lần; đen đậm + xanh + serif nghiêng | 1 từ/lần; đen + xanh + serif nghiêng (như ref-2) |
| Nền | Giấy kẻ kiểu bản vẽ | Trơn sáng không lưới + cảnh nền đen | Sáng trơn + nền tối gradient xanh tím |
| Khung host | Nửa dưới, khung chọn Figma | Ô bo góc ~38 % ngang, không khung Figma | Ô bo góc; mở đầu có khung Figma |
| Cảnh full mặt | Punch + CTA | Giữa video + CTA | Giây ~3 + CTA |
| Tracker mục | "Plugin No k" + ô 1–5 | Không có | "Plugin số" + chữ số serif + 5 chấm |
| SFX | Không rõ | Không rõ | Không rõ |
| Ngôn ngữ | Tiếng Anh | Tiếng Việt | Tiếng Việt |
| Tiêu đề 2 dòng | Dòng 2 sans, khung xanh | Dòng 2 serif nghiêng, khung xanh | Dòng 2 serif nghiêng, khung xanh |
| Bộ đếm GitHub | Ô số tô xanh | Thẻ đen đếm lên 158k→180k | Khoanh xanh số trên ảnh + pill số |
| Đồ họa tự dựng | Ít (1 minh họa nét) | Nhiều: icon, sơ đồ node, bảng trắng vẽ tay, chữ ma | Pill chú thích, bảng trắng vẽ tay, lưới 9 bước, TRƯỚC/SAU, terminal |
