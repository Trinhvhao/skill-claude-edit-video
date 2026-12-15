# Phân tích: talking head chia đôi màn hình (host + ảnh chụp web trên trang giấy kẻ)

**Nguồn:** `refs/ref-1.mp4`, video Instagram tải về ngày 2026-12-03 (720×1280, 30 fps, 42,8 s, H.264 + AAC 48 kHz stereo).
Nội dung: danh sách "5 plugin miễn phí giúp Claude thiết kế web như dân chuyên", tiếng Anh.
Hình và số đo nằm trong [analysis/](analysis/): `contact_1fps.jpg` (1 khung/giây), `keyframes_grid.jpg`, `transitions.jpg`, `frames/`, `transcript_words.srt|json` (whisper-cpp small, mốc từng từ).

## Tên gọi

Không có một tên chuẩn duy nhất. Dân làm content hay gọi là:
- **Split-screen talking head** / **"top-and-bottom" layout**: màn hình (screen recording, ảnh chụp web) ở trên, người nói ở dưới.
- **"Tool list" / "N tools you need" reel**: format danh sách đánh số.
- Phần chữ là **word-by-word captions** (caption hiện từng chữ, kiểu Hormozi nhưng tối giản).
- Lớp nền và khung chọn xanh là **"Figma canvas look"**: mọi thứ như đang nằm trên bàn vẽ thiết kế.

Gọi gọn bằng tiếng Việt: **"talking head chia đôi trên nền bàn vẽ"**.

**So với style đã lưu:** gần nhất với **UI Grid** (`styles/ui-grid/`, ref-2 cũng là "5 plugin", có thể cùng tác giả): cùng nền giấy kẻ, cùng chữ xanh đóng khung, cùng tracker số chương. Khác biệt chính: **host lộ mặt, quay thật, chiếm nửa dưới khung**, và hình là **ảnh chụp/quay màn hình thật**, không phải UI tự dựng bằng code. Paper Host cũng có host nhưng là host tách nền trên giấy, còn ở đây host nằm nguyên trong một khung chữ nhật.

## Số đo

| Hạng mục | Đo được |
|---|---|
| Cắt cảnh (scene > 0,25) | 18 lần trong 42,8 s → trung bình **~2,3 s một cảnh** |
| Mốc cắt (giây) | 2,6 · 3,67 · 5,67 · 8,13 · 12,87 · 14,33 · 17,17 · 19,37 · 21,33 · 23,33 · 26,13 · 27,83 · 29,17 · 33,33 · 34,33 · 36,3 · 38,2 · 39,3 |
| Khoảng lặng > 0,3 s dưới −40 dB | **0**: mọi chỗ ngập ngừng đã cắt sạch (jump cut) |
| Tốc độ nói | ~115 từ / 42,8 s ≈ **2,7 từ/giây**, nói ngay từ khung đầu (0,02 s) |
| Âm lượng | **−14,3 LUFS**, nền âm thấp nhất ~ −46 dB → có nhạc nền rất nhỏ chạy liên tục |

## Cấu trúc (timeline)

| Giây | Đoạn | Bố cục |
|---|---|---|
| 0–2,6 | **Hook**: "Claude can now design websites like a pro" | Chia đôi: tiêu đề 2 dòng ở trên (dòng 2 nền xanh), 2 nhân vật pixel nhỏ hai bên, ảnh web trong khung chọn xanh; host ở dưới |
| 2,6–3,7 | **Punch**: "…five free plugins" | Full mặt host, caption trắng giữa khung, "five" đóng khung xanh |
| 3,7–39,3 | **5 mục**, mỗi mục ~6–7 s | "Plugin No **N**" + dãy ô số 1-2-3-4-5 (ô hiện tại xanh, ô đã qua đen, ô sau xám) → ảnh web lớn → xen kẽ: (a) ảnh trên + host dưới, (b) chỉ ảnh, phóng to giữa khung |
| 39,3–42,8 | **CTA**: "comment 'Claude' down below…" | Full mặt host; chữ "comment" font viết tay trắng, "Claude" khung xanh |

## Từng lớp

1. **Khung quay (A-roll):** host ngồi chính diện, áo tối, micro thu âm đặt trước miệng trong khung, phông xám trơn, đèn mềm. Quay dọc hoặc ngang rồi crop. Nhiều tay (gesture) để có chuyển động.
2. **Nền:** trang giấy trắng ngà kiểu bản vẽ kỹ thuật: lưới mảnh, thước có số ở lề (10, 15, 20…), vài cung tròn mờ. Nền đứng yên, mọi thứ đặt lên trên.
3. **Khung host (nửa dưới):** host trong hình chữ nhật ~80 % bề ngang, đặt từ ~60 % chiều cao xuống tràn mép dưới, có **khung chọn Figma**: viền xanh 2 px + 8 ô vuông nhỏ ở góc và giữa cạnh. Có lúc hiện cả con trỏ chuột ở góc như đang kéo resize.
4. **B-roll (nửa trên):** ảnh chụp/quay trang web thật của từng công cụ (homepage, GitHub, gallery), bo góc nhẹ, bóng đổ mềm, thường có thanh trình duyệt. Chuyển động: **cuộn trang chậm**, ô số liệu được tô xanh (13,000 / 40,000 stars), lưới ảnh theme. Một mục có minh họa đường nét (lưới nút isometric + con trỏ) đúng lúc nói "react to your cursor".
5. **Caption:** **1 từ duy nhất** mỗi lần, đúng lúc nói, font sans hình học đậm (giống *Inter Tight / Satoshi Bold*), đen, đặt ngay dưới vùng ảnh (~45–55 % chiều cao). **Từ khóa** (số, tên, từ nhấn: *five, 13,000, 40,000, cursor, finished, telltale*) → chữ trắng trên **khung xanh bo góc** `≈ #1f8bff`. Trên cảnh full mặt: chữ trắng có bóng, đặt ở 1/3 dưới.
6. **Thẻ tiêu đề mục:** "Plugin No N" (N xanh) + 5 ô số vuông bo góc. Số N **đếm lên** khi vào mục mới (ô sáng xanh), tên công cụ in đậm ngay dưới ảnh ("Astryx", "Hallmark", "21st Dev MCP"…).
7. **Chuyển cảnh:** gần như toàn **cắt cứng** theo nhịp câu nói. Bên trong cảnh có chuyển động nhỏ (cuộn, đếm số, tô khung). Không có wipe hay zoom lớn. Đoạn full mặt có **punch-in** nhẹ (mặt to dần qua các khung).
8. **Âm thanh:** giọng là chính, nén chặt (−14 LUFS), nhạc nền rất nhỏ. Không nghe rõ SFX lớn; có thể có "pop" nhẹ khi khung xanh bật.
9. **Nhịp:** hook 2,6 s → punch 1 s → mỗi mục ~7 s, trong mỗi mục đổi hình ~2 s một lần → CTA 3,5 s. Tổng < 45 s.

## Vì sao nó hiệu quả

- Người xem thấy **cả mặt người** (tin tưởng) lẫn **thứ đang nói** (bằng chứng) cùng lúc.
- Dãy số 1-5 cho biết còn bao nhiêu mục → giữ người xem tới cuối.
- Caption một từ ép mắt dõi theo, từ khóa xanh = điểm nhớ.
- CTA "comment X" đẩy tương tác (thuật toán).

## Làm lại trong workspace này

1. **Quay:** điện thoại dọc 4K/1080p, ngang tầm mắt, phông trơn, đèn mềm 45°, mic cài áo hoặc mic để bàn lọt khung cũng được. Đọc kịch bản theo khuôn: hook (1 câu) → "và chỉ cần N thứ" → mỗi mục 2–3 câu (tên + con số + lợi ích) → CTA comment.
2. **Cắt im lặng:** `ffmpeg-skill` (silence removal) để không còn khoảng lặng > 0,3 s.
3. **Transcript:** `whisper-cpp` với `-ml 1 -oj` để có mốc từng từ (tiếng Việt: model `small`, `-l vi`).
4. **Chuẩn bị b-roll:** chụp/quay màn hình trang web của từng công cụ (của chính mình, không lấy ảnh từ video tham khảo), bỏ vào `projects/<slug>/` theo `footage-director`.
5. **Dựng bằng HyperFrames:** một composition 1080×1920: nền giấy kẻ (CSS grid + SVG thước), `<video>` host trong khung chọn xanh ở nửa dưới, ảnh web nửa trên có cuộn bằng GSAP, caption 1 từ đọc từ JSON whisper, thẻ "Mục N" + 5 ô số, cảnh full mặt ở hook/CTA. Phần caption, khung chọn xanh và tracker có thể lấy lại từ skill `my-style-ui-grid`.
6. **Âm thanh & xuất:** nhạc nền nhỏ từ `library/`, chuẩn −14 LUFS bằng `ffmpeg-skill`, render bằng `plugin-cli.mjs render`.

Không dùng lại logo, handle, lời thoại hay ảnh chụp của video tham khảo.

---

<a id="ref-2"></a>
# Ref-2: giới thiệu một công cụ, creator Việt

**Nguồn:** `refs/ref-2.mp4` (720×1280, 30 fps, 38,3 s), tiếng Việt. Nội dung: "DeepSeek ra mắt Claude Code của riêng họ" (giới thiệu một công cụ, không phải danh sách N mục).
Hình: [analysis/ref-2/](analysis/ref-2/) (`contact.jpg`, `keyframes_grid.jpg`, `frames/`, transcript).

## Số đo

| Hạng mục | Đo được |
|---|---|
| Cắt cảnh (scene > 0,25) | 11 lần / 38,3 s → TB **~3,2 s**; mốc: 2,47 · 5,9 · 7,67 · 10,3 · 13,4 · 20,27 · 22,17 · 25,5 · 27,9 · 34,1 · 36,0 |
| Khoảng lặng > 0,3 s dưới −40 dB | **0** (cắt sạch như ref-1) |
| Âm lượng | **−14,0 LUFS** (gần như ref-1) |
| Tốc độ nói | ~190 tiếng / 38,3 s ≈ **5 tiếng/giây** (tiếng Việt, rất nhanh). Whisper nghe sai nhiều tên riêng: "Nipstick" = DeepSeek, "Cloud Code" = Claude Code, "Honest" = Harness → phải soát tay |

## Giống ref-1

- Bố cục chia đôi: **tiêu đề 2 dòng** ở trên (dòng 1 sans đen đậm, dòng 2 nền xanh), ảnh web/terminal ở giữa trên, **host ở nửa dưới**.
- Caption **1 từ/lần** ngay dưới vùng hình (~50 % H).
- Số liệu GitHub là "bằng chứng": thẻ đen **"158.000+ → 180.000+ sao trên GitHub" đếm lên**, ô Star được khoanh xanh, nhãn cam "Chưa đầy 1 tuần".
- Cảnh full mặt xen giữa (~20 s) và ở **CTA "comment DeepSeek"**.
- Nhân vật pixel (mascot Claude Code) dùng làm điểm nhấn.

## Khác ref-1 (để thành tùy chọn trong skill)

| Lớp | Ref-2 |
|---|---|
| Nền | Trang sáng trơn xám-xanh nhạt **không lưới**; xen cảnh **nền đen** với thẻ terminal/plugin viền xanh phát sáng |
| Khung host | **Ô vuông bo góc** ~38 % ngang, đặt giữa, **không có khung chọn Figma**, không tràn mép |
| Quay host | Camera trước điện thoại trong phòng (tủ gỗ, tường xanh), cầm **mic không dây** trong tay, áo thun trắng: kiểu quay nhanh, ít đầu tư |
| Dòng 2 tiêu đề | **Serif nghiêng** (kiểu Playfair Italic) trắng trên khung xanh, thay cho sans của ref-1 |
| Caption | 3 kiểu xen nhau: sans đen đậm, **sans xanh** (số, từ khóa), **serif nghiêng** đen/xanh (từ cảm xúc, như UI Grid). Cảnh full mặt: chữ trắng mờ |
| Đồ họa riêng | **Chữ ma** serif nghiêng cỡ lớn mờ sau nội dung ("plugin", "tools"); hàng **icon app** bật ra từng cái (Mô hình, Công cụ, Bộ nhớ, Vòng lặp) + gạch xanh "Tất cả là plugin"; **sơ đồ bảng trắng vẽ tay** có bút dạ thật vẽ, gạch chéo "tools" thay bằng "yours"; sơ đồ node "DeepSeek Harness → Claude Code + Codex" với nhãn sub-agent; **bộ đếm 50 → 53 tool** có icon xoay quanh |
| Khung không có host | Nhiều đoạn dài **chỉ có đồ họa** (13–20 s, 22–34 s), host vắng khỏi khung |
| Cấu trúc | Hook tin tức → con số GitHub → khác gì (tùy biến) → giải thích bằng sơ đồ → chạy với mọi model → sub-agent → số tool → "miễn phí, mã nguồn mở" → CTA |

## Kết luận tạm sau 2 ref

Lõi chung của style: **host ở nửa dưới + hình bằng chứng ở nửa trên + tiêu đề 2 dòng (dòng 2 khung xanh) + caption 1 từ + bộ đếm số GitHub + cảnh full mặt ở CTA "comment X" + cắt sạch khoảng lặng + −14 LUFS**.
Phần thay đổi theo video: nền (lưới hay trơn, sáng hay tối), khung host (Figma hay bo góc), dạng nội dung (danh sách N mục hay giới thiệu 1 công cụ), đồ họa minh họa (ảnh web thật hay sơ đồ/bảng trắng/icon tự dựng).

---

<a id="ref-3"></a>
# Ref-3: bản tiếng Việt của ref-1 (cùng creator với ref-2)

**Nguồn:** `refs/ref-3.mp4`, Instagram reel `DgfV2JvyD1A` (kênh Hoàng Minh / gambit.is.me), tải bằng yt-dlp ngày 2026-12-03. 1080×1920, **60 fps**, 48,7 s, tiếng Việt.
Hình: [analysis/ref-3/](analysis/ref-3/) (`contact.jpg`, `keyframes_grid.jpg`, `frames/`, transcript).

## Phát hiện quan trọng

Ref-3 **dịch gần như từng câu kịch bản của ref-1** ("Claude giờ thiết kế web như designer chuyên nghiệp… 5 plugin… Astryx… Hallmark 61.000 sao… 21st Dev MCP… Hairline… Unslop… comment Design") rồi **dựng lại toàn bộ đồ họa** theo bộ khung riêng của creator (giống ref-2). Số liệu được cập nhật (Hallmark 40k → 61k sao), ảnh chụp web là ảnh chụp lại, không lấy từ ref-1.
→ Quy trình của creator gần như chắc chắn là: lấy reel tiếng Anh đang viral → dịch/viết lại kịch bản → tự quay host → **tự chụp lại web, GitHub** → dựng đồ họa bằng code (HTML/motion), mỗi video cùng một bộ thành phần.
Kênh mình **không chép lời** như vậy (quy tắc CLAUDE.md); chỉ học bộ khung và cách tự lấy minh họa.

## Số đo

| Hạng mục | Đo được |
|---|---|
| Cắt cảnh | 22 lần / 48,7 s → TB **~2,1 s**; mốc: 1,17 · 2,4 · 3,77 · 6,33 · 8,77 · 10,2 · 12,1 · 14,4 · 15,73 · 17,43 · 20,4 · 25,43 · 28,0 · 30,4 · 31,87 · 34,27 · 36,67 · 38,17 · 39,77 · 42,2 · 44,47 · 46,4 |
| Khoảng lặng > 0,3 s | **0** |
| Tốc độ nói | ~223 tiếng / 48,7 s ≈ **4,6 tiếng/giây** |
| Âm lượng | **−14,1 LUFS** |

## Bộ thành phần (giống ref-2, thêm phần "danh sách")

- **Tiêu đề 2 dòng**: dòng 1 sans đen đậm, dòng 2 **serif nghiêng trắng trên khung xanh** ("như designer chuyên nghiệp", "Chuẩn của kỹ sư Meta", "Hơn 61 nghìn sao GitHub").
- **Thẻ mục**: "Plugin số" + chữ số bằng chữ ("Một", "Hai"… serif nghiêng khung xanh) + **chấm phân trang** 5 chấm (chấm hiện tại xanh). Khi vào mục, con trỏ gõ "|" nhấp nháy rồi chữ hiện.
- **Nhãn nhỏ góc trên** kiểu pill "PLUGIN 1 · Astryx" (mono, khung xanh).
- **Ảnh web thật** trong cửa sổ trình duyệt, kèm **pill màu** chú thích ngay dưới: xanh "Design system", xanh lá "Do Meta xây dựng", "✓ Kỹ sư Meta dùng", "10.000+ component", "Phản ứng theo con trỏ".
- **Khoanh xanh** đúng con số trên ảnh (13.000 apps, ★ 61.000, 10.000+).
- **Bảng trắng vẽ tay** với bút dạ thật (mockup bị gạch chéo → mockup mới) cho ý "không còn trông giống AI".
- **Lưới 9 ô** "Dựng lại qua 9 bước" (Khoảng cách, Màu sắc, Icon, Câu chữ, Kiểu chữ, Bố cục, Chi tiết, Hình ảnh, Chuyển động) tick xanh lần lượt; **TRƯỚC / SAU** cho Unslop.
- **Terminal Claude Code** thật (`/unslop this dashboard`).
- Nền: sáng xám-xanh, xen **nền tối gradient xanh tím** cho đoạn chỉ có hình. Host: ô bo góc, mở đầu có khung chọn Figma (giống ref-1), mic không dây cầm tay; full mặt ở giây ~3 và CTA.
- Caption 1 từ: sans đen / sans xanh (số, từ khóa) / serif nghiêng (từ cảm xúc), chữ trắng mờ trên cảnh full mặt.
