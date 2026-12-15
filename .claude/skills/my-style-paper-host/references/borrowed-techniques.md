# Kỹ thuật mượn từ Remotion và Motion Skills

HyperFrames là bộ dựng chính. Tệp này giữ lại những gì đáng học từ bộ skill Remotion (đã chuyển vào `.claude/skills-archive/`) và từ các gói Motion Skills của iart-ai (mã nguồn tham khảo ở `tools/source/motion-packs/`), viết lại cho HyperFrames + GSAP. Đây là điểm bắt đầu; phong cách giấy, bố cục và màu vẫn theo `SKILL.md`.

## 1. Mỗi phần tử có thời điểm riêng

Từ gói `b-roll-skills`. Đừng cho cả cụm đồ họa vào cùng một lúc; quyết định cho từng phần tử:

| Kiểu | Dùng cho | Đặt tween ở |
|---|---|---|
| **Dẫn trước ~0,2 s** (6 frame ở 30 fps) | Khung, thẻ, trục, cấu trúc thư mục — thứ mắt cần chuẩn bị | `wordStart - 0.2` |
| **Khớp đúng từ** | Số, giá, %, tên công cụ, kết quả | `wordStart` (đọc được tại đó, không chỉ mới bắt đầu hiện) |
| **Chờ tới lúc lộ** | Câu chốt, câu phủ định, đáp án được giữ kín | Từ lộ ra; không lộ đáp án sớm |

Ví dụ “doanh thu tăng 30%”: thẻ biểu đồ vào trước 0,2 s, cột cuối và chữ **30%** dừng hẳn đúng lúc nói “30%”.

Mốc lấy từ transcript có timestamp từng từ (`whisper-cpp`), không chia đều thời lượng câu.

## 2. Hook và giữ người xem

Từ gói `short-form-video` và `explainer-video`:

- **Một ý mỗi video.** Không nói được ý đó trong một câu thì chưa có video.
- **Mở một khoảng trống trong 3 giây đầu, đóng ở cuối.** Không trả lời sớm.
- **Hook đọc được từ frame đầu.** Hình mạnh nhất có ngay; không fade từ nền trống hay từ đen. Hiệu ứng mờ khi vào vẫn dùng được, nhưng caption đầu phải rõ trong khoảng 0,1 s.
- **Thay đổi hình mỗi 2–4 giây, khoảng cách không đều.** Đều như máy đếm nhịp thì nhàm.
- **Punch-in là điểm ngắt rẻ nhất:** phóng wrapper chứa host lên 1,08–1,12 trong 0,25 s (`back.out(1.6)`) đúng nhịp nhấn, không cần footage mới. Phóng host và cutout cùng một wrapper.
- **Bố cục kịch bản giải thích:** vấn đề ~20% → giải pháp ~15% → cách làm ~45% (chậm nhất, mỗi bước giữ đủ để đọc) → kết quả và lời kêu gọi ~20%.
- **Vòng lặp (tùy chọn):** khung cuối khớp bố cục khung đầu, hoặc câu cuối nối được vào câu đầu.
- Tốc độ nói: đo từ giọng thật của người dẫn rồi tính độ dài kịch bản, không dùng số chung.

## 3. Vùng an toàn 9:16 (1080×1920)

| Vùng | Giữ trống |
|---|---|
| Trên | ~120 px (tên tài khoản, âm thanh) |
| Dưới | ~320 px (mô tả, nút, thanh nhạc) |
| Phải | ~120 px (cột thích, bình luận, chia sẻ) |
| Vùng an toàn chung | khung giữa ~900×1400 |

`npx hyperframes check` đã cảnh báo vùng an toàn của TikTok/Shorts; vẫn xem bằng mắt.

## 4. Caption

- Mốc từ transcript từng từ thật; không chia đều theo câu.
- Cụm 1–4 từ khi năng lượng cao; 2–6 từ cho phong cách giấy.
- Luôn xuất thêm `.srt` cùng nội dung để đăng kèm hoặc dùng cho trợ năng.
- Tô sáng từ đang nói (karaoke) là **tùy chọn**; phong cách giấy của video mẫu không dùng.

## 5. Chữ động

Từ gói `kinetic-typography`, viết lại bằng GSAP:

| Hiệu ứng | GSAP |
|---|---|
| Lộ từ dưới mặt nạ (sang nhất) | cha `overflow: hidden`; con `fromTo({ yPercent: 110 }, { yPercent: 0, ease: "power3.out" })` |
| Mờ sang rõ | `fromTo({ opacity: 0, filter: "blur(12px)" }, { opacity: 1, filter: "blur(0px)" })`, ngắn 0,15–0,25 s |
| Lau theo hướng | `fromTo({ clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)" })` |
| So le từng chữ cái | tách ký tự, `stagger: 0.03`; chỉ cho chuỗi ngắn |

Tách theo dòng cho cảm giác sang, theo từ cho năng lượng, theo ký tự cho vui; ký tự trên câu dài sẽ rối.

## 6. Lò xo của Remotion trong GSAP

| Remotion `spring()` | GSAP gần tương đương |
|---|---|
| `damping 12, mass 0.6` (pop nhẹ có vượt) | `back.out(1.6)`–`back.out(2)`, 0,3–0,45 s |
| Lò xo nảy rõ | `elastic.out(1, 0.5)`, 0,6–0,8 s; dùng tiết chế |
| `damping 200` (không vượt) | `power3.out` |

## 7. Nguyên tắc nội dung

- Chữ trên màn hình dùng đúng lời người nói, hoặc số và tên lấy từ tài liệu của người dùng. Không bịa số liệu hay câu trích. Transcript nghe nhầm một con số thì để nó ngoài màn hình và báo lại.
- Nền sáng là mặc định. Neon trên nền đen là lựa chọn quen tay của AI; chỉ dùng khi brand yêu cầu hoặc chủ đề vốn ở nền tối (terminal, bầu trời đêm).
- Kiểm tra bằng khung hình trước khi render: đầu, giữa từng cảnh, cuối (`npx hyperframes snapshot --at …`).

## 8. Khi nào lấy lại Remotion

Các skill Remotion chỉ được cất, không xóa. Chuyển lại từ `.claude/skills-archive/` vào `.claude/skills/` khi cần:

- **Xuất timeline OpenTimelineIO** để mở trong Premiere hay DaVinci Resolve (`remotion-render`).
- **Render hàng loạt trên cloud** cho hàng trăm video theo dữ liệu (Remotion Lambda).
- Dự án do lập trình viên React viết sẵn.

Chuyển dự án Remotion có sẵn sang HyperFrames thì dùng `remotion-to-hyperframes` (vẫn đang bật).
