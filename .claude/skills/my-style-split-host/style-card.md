# Style card: SPLIT HOST

Rút từ 3 reel (research: `<ROOT>/styles/split-host/`, bảng so sánh ở `WORKFLOW.md`). Canvas **1080×1920, 30 fps**.

## Lõi: giống nhau ở cả 3 reel, luôn giữ

| Thứ | Quy tắc |
|---|---|
| Bố cục | **Hình bằng chứng ở nửa trên** (ảnh web, GitHub, terminal), **host thật ở nửa dưới**. Không có host thì hình phóng to giữa khung |
| Tiêu đề 2 tầng | Dòng 1 sans đen đậm 58 px. Dòng 2 **serif nghiêng trắng trên khung xanh** 66 px, bo 12 px (ref-2/3; ref-1 dùng sans) |
| Caption | **1 từ mỗi lần**, đúng lúc nói, pop vào 0,12 s (`scale .86→1`, blur 6→0), tắt khi từ sau tới. Sans 800 74 px |
| Nhấn | `[từ]` trắng trên khung xanh bo 16 px (số, tên, từ khóa); `*từ*` serif nghiêng xanh (từ cảm xúc); `**từ**` sans xanh |
| Bằng chứng | Mỗi mục có **ít nhất một con số thật** (số sao, số người dùng, phiên bản) hiện bằng bộ đếm hoặc khoanh xanh đúng chỗ trên ảnh thật |
| Full mặt | Có **punch** sớm (~3 s, 1–1,5 s) và **CTA** cuối "Comment `[TỪ KHÓA]`" trên full mặt, zoom chậm 1,00→1,08 |
| Nhịp | Cắt sạch khoảng lặng (0 chỗ > 0,3 s), đổi hình ~2–3 s một lần, **cắt cứng** giữa cảnh; chuyển động nằm **trong** cảnh |
| Âm thanh | Giọng nén chặt, cả bài **−14 LUFS**; nhạc nền rất nhỏ chạy suốt (nền ~ −46 dB) |
| Lời nói | Nói ngay từ khung đầu. Tiếng Việt ~4,6–5 tiếng/giây (nhanh), câu ngắn |

## Biến thể: chọn theo video

| Thứ | Lựa chọn |
|---|---|
| Dạng nội dung | **Danh sách N mục** (ref-1/3: tracker "Bước/Mục số" + chữ số bằng chữ + chấm) hoặc **giới thiệu 1 công cụ** (ref-2: không tracker, nhiều sơ đồ) |
| Nền | Giấy kẻ ô 54 px sáng `#f6f5f1` (mặc định) · cảnh **nền tối** gradient `#23306b → #0b0d1a` cho đoạn chỉ có hình, chữ trắng |
| Khung host | **Khung chọn Figma** (viền 3 px xanh + 8 ô vuông 18 px, ref-1, mở đầu ref-3) hoặc ô bo góc trơn (ref-2/3) |
| Đồ họa tự dựng | pill chú thích dưới ảnh · bộ đếm thẻ đen · terminal gõ lệnh · TRƯỚC/SAU · lưới N bước tick xanh · sơ đồ node · hàng icon bật lần lượt · chữ ma serif mờ sau nội dung · bảng trắng vẽ tay |

## Bảng màu

| Vai trò | Màu |
|---|---|
| Nhấn (khung, chấm, viền chọn) | xanh `#1f8bff` |
| Chữ | `#111`; trên tối/full mặt `#fff` + bóng `0 4px 22px rgba(0,0,0,.55)` |
| Đúng/xong | xanh lá `#22a55b` · nhãn "mới/nhanh" cam `#ff7a1a` |
| Thẻ số | nền `#111`, chữ trắng 96 px, chú thích `#cfd3da` 28 px |
| Terminal / cửa sổ tối | `#0d1117`, viền phát sáng xanh |

Chỉ một màu nhấn (xanh). Gradient thương hiệu của kênh chỉ dùng nếu muốn ở tiêu đề hook (xem `library/brand/BRAND.md`).

## Kiểu chữ

Manrope 800 (sans, có tiếng Việt) · Instrument Serif Italic (dòng 2 tiêu đề, từ cảm xúc) · JetBrains Mono (terminal, nhãn nhỏ). Font nằm trong `template/assets/fonts/`.

## Bố cục (px trên canvas 1080×1920)

| Vùng | Toạ độ |
|---|---|
| Tiêu đề / tracker | top 140 (2 dòng), chấm mục top 340 |
| Cửa sổ trên | left 90, top 390, rộng 900 (thanh trình duyệt 40 + ảnh 1280×860 thu còn 900×605) |
| Cửa sổ lớn (không host) | left 40, top 400, rộng 1000 (ảnh 672 cao) |
| Caption | split: top 1040 · low/dark: 1250 · full: 1480 |
| Host chia đôi | left 150, top 1150, 780×800, tràn mép dưới |
| Pill dưới ảnh | top ~1110–1140 (không host) hoặc ngay dưới cửa sổ |
| Tên kênh (CTA) | góc dưới trái, avatar tròn viền xanh + "Trinh Hao IT" + "@itlamcontent" |

Khoanh xanh trên ảnh: `left = x × 900/1280 − 8`, `top = 40 + y × 900/1280 − 8`, `w = w × 900/1280 + 16`, `h = h × 900/1280 + 16` (x, y, w, h lấy từ `facts.json` → `marks`).

## Khuôn kịch bản

| Đoạn | Dài | Host | Ví dụ |
|---|---|---|---|
| Hook | 2,5–3 s | split | "Muốn làm phụ đề tiếng Việt, chạy ngay trên máy?" |
| Punch | 1–1,5 s | full | "[Miễn phí] luôn." |
| Mỗi mục | 5–9 s | split ↔ off | Tên + **con số thật** + lợi ích; một cảnh thao tác thật |
| CTA | 2,5–3,5 s | full | "Comment [TỪ KHÓA], mình gửi hướng dẫn" |

Tổng 20–50 s. Mỗi câu chỉ khẳng định điều đã kiểm chứng được (số lấy từ API/trang lúc làm, ghi ngày trong `facts.json`).
