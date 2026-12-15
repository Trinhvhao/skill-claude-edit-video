# Ref-1 được làm như thế nào (rút ra từ bản dựng lại)

Nguồn: `refs/ref-1.mp4` (83,6 s, 720×1280, 30 fps). Bản dựng lại khung theo khung nằm ở `projects/ref1-rebuild/`. Mọi số đo dưới đây là con số đã dùng trong bản dựng và đã so khớp với bản gốc.

## Kết luận ngắn

Video này **gần như chắc chắn được dựng bằng code** (HTML/React + một thư viện chuyển động, kiểu Remotion hoặc HyperFrames), không phải kéo keyframe trong After Effects hay CapCut. Bằng chứng:
- Mọi chuyển động trúng đúng **từ được nói**, sai lệch dưới 0,1 s, suốt 84 giây. Làm tay cực khó, còn code đọc timestamp từ Whisper thì làm được ngay.
- Tất cả thẻ đều chung một "design system": bo góc 16 px, viền 1,5 px, cùng một bóng đổ, cùng font Inter và JetBrains Mono, cùng màu xanh `#3b6fd8`. Đây là CSS được dùng lại.
- Chữ và hình sắc nét ở mọi khung, không có nhòe chuyển động hay nhiễu nén của footage quay màn hình.
- Bản dựng lại chỉ cần khoảng 900 dòng HTML + GSAP là ra được gần y hệt.

## Bộ khung: một trang giấy liên tục

- **Gần như không cắt cảnh.** Cả video chỉ có 2 lần cắt thật (19,07 s và 54,77 s). Mười một "chương" còn lại nối với nhau trên **một trang lưới duy nhất**.
- **Thanh tiến trình dọc bên trái.** Một đường ray xám có phần tô xanh, avatar là "đầu đọc", kèm viên thuốc `01 Desktop app` → `11 Feedback`. Khi sang chương mới, avatar trượt xuống đường ray (0,38 s, `power2.in`) kèm vạch tốc độ đứt nét, nội dung cũ bị đẩy lên trên (y −420, 0,4 s). Người xem cảm thấy như **camera cuộn theo** dù không có camera.
- **Kết thúc**, đường ray "mở ra" thành checklist 13 mục, avatar đi xuống và tick từng mục. Đây là cách tóm tắt cả video bằng chính thứ đã dẫn đường từ đầu.

## Caption: chữ là nhịp

- Mỗi từ hiện ra **đúng lúc được nói**, mờ sang rõ (`blur 7px → 0`, 0,2 s). Từ đang nói màu đen, từ đã nói chuyển xám `#8c8c8c`. Mỗi lần chỉ một dòng, đặt ở 13–15 % chiều cao khung.
- Ba kiểu nhấn: **đậm** (`Claude`, `setup`), *serif nghiêng* cho từ cảm xúc (*finished*, *normally*), và từ khóa đóng **khung chọn kiểu Figma** (nền xanh 13 %, viền 1,5 px, chấm tròn ở 2 góc).
- Cách làm: Whisper xuất timestamp từng từ → một script gán class cho từng từ → GSAP xếp lịch theo đúng giây.

## Quy tắc vàng: hình đi theo lời

Mỗi danh từ hay hành động được nói ra là một "nhịp" hình. Ví dụ đo được:

| Lời | Giây | Hình làm gì |
|---|---|---|
| "lock" | 2,90 | huy hiệu "Secure" lật thành "Setup locked" màu đen |
| "60 seconds" | 4,70 | huy hiệu tròn xanh 60 đóng dấu vào góc thẻ (scale 2→1, xoay −20°→0, `back.out`) |
| "download" | 7,40 | thanh tải đếm 0→94 % rồi đổi thành nút OPEN |
| "Code" | 9,75 | ô chọn trượt từ Chat sang Code |
| "not in the browser" | 10,4–11,0 | chip "claude.ai in a browser" hiện ra, bị gạch đỏ, thêm dấu ✕ |
| "folder… AI Video Editor" | 12,3 / 13,9 | thư mục bật ra, tên được gõ từng chữ |
| "three subfolders" | 15,0 | cây thư mục tự vẽ (stroke-dashoffset), 3 thư mục con rơi xuống đúng lúc đọc tên |
| tên từng công cụ | 28,2–35,3 | mỗi tên là một nút nối vào Claude, bộ đếm "n/5 tools" nhảy theo |
| "paste this prompt" | 39,8 | danh sách cài tay đổ nghiêng rơi xuống, thẻ PROMPT 01 bay vào vòng "Running…" |
| "links" | 46,4 | dây đỏ kéo từ 5 ảnh polaroid xuống thẻ prompt, số link đếm 0→5 |
| "not a copy" | 51,2 | dòng đỏ "make it a copy" bị gạch, dòng xanh "make it inspired by them" chèn vào (kiểu diff code) |
| "dead air" | 61,2 | hai vạch cắt đỏ, đoạn sóng âm ở giữa biến mất |
| "Comment, editor" | 75,4 | các phím E-D-I-T-O-R nhấn xuống lần lượt (70 ms/phím) |

## Bộ từ vựng chuyển động (dùng lại ở mọi cảnh)

- **Vào:** mờ → rõ, nâng lên 30 px, 0,35–0,45 s, ease `back.out(1.6)` (vượt nhẹ rồi về). Nhóm phần tử so le nhau 0,05–0,1 s.
- **Ra:** mờ dần 0,12–0,25 s, hoặc cả cụm bị đẩy lên khi sang chương.
- **Đóng dấu:** từ to gấp 2 lần, xoay nghiêng, về 1 trong 0,35 s, `back.out(2.2)`.
- **Vẽ nét:** cây thư mục, dây nối công cụ, dây đỏ, đường cong, quỹ đạo máy bay giấy đều là SVG `stroke-dashoffset` chạy từ độ dài nét về 0.
- **Thẻ là "máy trạng thái":** cùng một thẻ đổi trạng thái thay vì thay thẻ mới (0 % → OPEN, Secure → Locked, unknown? → 5 links, Locked → Unlocked). Mắt người xem không phải tìm lại chỗ để nhìn.
- **Gõ chữ:** cắt chuỗi theo thời gian (`AI Video Editor`, đường dẫn thư mục, `@handle`).
- **Bộ đếm:** tween một con số (1.284.069 → 1.284.491; 0/5 → 5/5; số follower +1).
- **3D giả:** chồng lớp Video / Cuts / Captions / Music là các tấm phẳng đặt trong khung isometric tĩnh (`rotateX 56° rotateZ −36°`), rồi rơi xuống từng tấm.
- **Con trỏ "bấm":** mũi tên bay vào, nút co lại 0,92 rồi bật lên, trạng thái đổi Follow → ✓ Following.

## Màu và chữ

Nền `#fbfbfb` với lưới mờ. Một màu nhấn duy nhất là xanh `#3b6fd8`. Đỏ chỉ dùng cho "sai" (gạch, cắt, REC), xanh lá chỉ dùng cho "xong" (✓ Read, Following). Riêng cảnh kết đổi sang nền gradient trắng → xanh nhạt để báo hiệu phần kêu gọi hành động.
Font: sans tròn kiểu Inter cho chữ chính, JetBrains Mono cho nhãn kỹ thuật, Instrument Serif nghiêng cho từ cảm xúc (trước đây EB Garamond; đổi ngày 2026-12-03 vì khớp với reel mẫu hơn).

## Làm lại bằng bộ công cụ của bạn

1. Viết kịch bản rồi đọc thành voice-over.
2. Dùng `whisper-cpp` lấy timestamp từng từ.
3. Dùng `my-style-ui-grid` (template) hoặc `projects/ref1-rebuild/hf` (đủ 11 kiểu cảnh): mỗi cảnh là một file HTML, mỗi nhịp hình là một dòng `tl.fromTo(..., <giây của từ>)`.
4. Kiểm tra bằng `hyperframes snapshot --against <video mẫu>` để so từng khung, sau đó render.
