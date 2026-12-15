---
name: my-style-paper-host
description: "Style riêng PAPER HOST (giấy + host tách nền) của kênh Trinh Hao IT. Biến video nói trực diện, transcript hoặc kịch bản thành storyboard và bản dựng video dọc 9:16 kiểu hướng dẫn trên nền giấy, với host tách nền, đồ họa minh họa theo lời, tiêu đề từng bước và caption tiếng Việt theo cụm. Dùng khi dựng TikTok, Reels hoặc Shorts giải thích quy trình theo phong cách paper motion explainer. Gọi khi người dùng nói 'style paper', 'style giấy', 'style paper host', 'style có mặt mình'. Host tách nền đứng trên nền giấy trơn; host trong khung chia đôi với ảnh web thật là my-style-split-host, 'style lưới giấy' là my-style-ui-grid."
---

# Style PAPER HOST — giấy + host tách nền

Dùng lời nói làm trục thời gian, người dẫn làm điểm neo, đồ họa làm bằng chứng. Mượn cách tổ chức khung hình và nhịp dựng; dùng kịch bản, tài sản và nhận diện riêng. Đọc [phân tích video mẫu](references/video-breakdown.md) khi cần đối chiếu. Video gốc, khung hình, transcript và phân tích đầy đủ (hook từng 0,2 s) nằm ở `<ROOT>/styles/paper-host/` (`ANALYSIS.md`, `HOOK-COMPARISON.md`, `refs/`).

Dựng bằng HyperFrames (bộ chính). Trước khi viết hiệu ứng, đọc [kỹ thuật mượn từ Remotion và Motion Skills](references/borrowed-techniques.md): thời điểm cho từng phần tử, hook, vùng an toàn 9:16, chữ động và bảng đổi lò xo sang GSAP. Chọn và xếp footage theo skill `footage-director`.

## 1. Chọn sản phẩm theo đầu vào

- **Chỉ có chủ đề:** viết kịch bản 45–60 giây (hoặc theo brief), kèm storyboard với timecode ước tính.
- **Có transcript:** chia theo cụm nghĩa; dùng timestamp nếu transcript có sẵn. Nếu không, ghi mốc là ước tính, không gọi đó là sync cuối.
- **Có footage:** kiểm tra độ dài, FPS, tiếng và khả năng tách nền; ưu tiên bám waveform và transcript thực tế. Giữ file gốc, không gửi footage ra dịch vụ ngoài khi chưa được phép.
- **Yêu cầu dựng video:** nếu có trình dựng hoặc renderer phù hợp, tạo preview rồi mới xuất MP4 sau khi duyệt, trừ khi người dùng yêu cầu render thẳng. Nếu không có, giao storyboard, danh sách asset và spec dựng thay vì báo đã render.

## 2. Viết kịch bản theo hình ảnh

1. Mở bằng một ví dụ trực quan hoặc kết quả trong giây đầu. Nêu vấn đề và lời hứa, rồi cho thấy nhanh các bước. Không mở bằng logo đứng riêng.
2. Chia phần thân thành 3–4 bước nếu nội dung phù hợp. Mỗi bước có một hành động và một đạo cụ nhìn thấy được: ví dụ cửa sổ → thao tác; thư mục → cấu trúc; storyboard → khâu duyệt.
3. Kết bằng hình tổng kết tái sử dụng đạo cụ chính, rồi một hành động CTA rõ ràng nếu brief cần. Không chép câu hook, handle, từ khóa CTA hay tài sản của clip tham chiếu.

## 3. Dựng bộ layout

Thông số bên dưới là điểm bắt đầu cho canvas **1080×1920**, không phải thông số đo chính xác từ clip nguồn. Tọa độ tính từ mép trên.

| Thành phần | Layout host + đồ họa | Layout đồ họa chiếm khung |
|---|---|---|
| Tiêu đề bước | Tâm khoảng 15–17% H, ngang giữa; tô gạch phần “Bước N.”, tên bước màu mực | Giữ vị trí nếu còn trong chương; bỏ khi cần chỗ cho tài liệu lớn |
| Đồ họa | Trong dải 20–46% H, rộng khoảng 55–75% W, tránh sát tiêu đề lẫn caption | Tăng độ phủ trong dải 18–68% H; phóng phần cần đọc, không nhồi nguyên screenshot |
| Caption | Tâm khoảng 49–51% H, trên đầu host | Tâm khoảng 76–79% H; kiểm tra vùng bị UI nền tảng che |
| Người dẫn | Cutout từ ngực trở lên, ngang giữa, bề rộng khoảng 52–58% W; đỉnh đầu khoảng 55–57% H, chạm đáy | Ẩn host, giữ lời dẫn chạy qua đoạn minh họa và đưa host trở lại khi chuyển ý hoặc CTA |

- Nền trắng ngà hơi lạnh như `#F8F9F3`, vân giấy/vải rất nhẹ. Gợi ý màu mực `#171712`, gạch nung `#AD452B` và xanh thư mục `#83CCE8`. Giữ xanh cho đạo cụ chính; dùng màu gạch cho chỉ dẫn, nhãn và từ khóa.
- Sans đậm có đủ dấu tiếng Việt (Be Vietnam Pro hoặc Inter hỗ trợ tiếng Việt), khoảng 56–68 px cho tiêu đề/caption; caption tối đa 2 dòng. Thẻ giấy sáng, góc bo nhẹ, bóng mềm; viền mảnh và mũi tên chấm cho sơ đồ. Dùng mockup hoặc ảnh tự có quyền sử dụng.
- Với footage mới: quay dọc, ngang mắt, ánh sáng đều, chừa khoảng tay/cằm. Tách nền trước khi bố trí; nếu viền tóc hoặc tay lỗi, sửa matte hoặc chuyển sang crop có chủ đích thay vì chấp nhận quầng. Xem thử trên điện thoại với UI đích.

## 4. Dựng theo lời

- **Sync trước, motion sau.** Bỏ khoảng lặng thừa và câu lặp, giữ nhịp lấy hơi tự nhiên. Cắt theo câu hoặc điểm chuyển ý. Khi cần giấu jump cut rõ, dùng insert đồ họa.
- **Caption theo cụm nghĩa**, thường 2–6 từ, bắt đầu theo lời thực tế. Giữ vị trí ổn định trong cùng layout; xuống dòng theo nghĩa, không tách từ ghép tùy tiện. Không cần karaoke từng từ; chỉ tô màu khi có trọng tâm rõ.
- **Đồ họa xuất hiện khi danh từ/thao tác được nói đến.** Đừng thay cả cảnh chỉ vì caption đổi. Ví dụ: cho thư mục cha vào trước, vẽ nhánh, mở lần lượt từng thư mục con; hoặc giữ cửa sổ nguyên chỗ rồi nối thêm check/badge theo câu thoại.
- **Motion gợi ý:** fade + dịch 12–32 px hoặc scale 96→100%, ease-out trong 150–250 ms; stagger 60–120 ms cho nhóm thẻ. Giữ hình đủ đọc. Có thể cut thẳng khi cần đổi bố cục; dùng blur/fade ngắn cho trạng thái ra, không áp một transition cho mọi cảnh. Đây là preset đề xuất, không phải keyframe trích xuất.
- Ưu tiên lời thoại rõ; nhạc nền và SFX chỉ là tùy chọn. Giảm nhạc dưới lời nếu dùng, kiểm tra clipping và nghe thử loa điện thoại.

## 5. Giao storyboard và kiểm tra

Giao bảng `In–Out | Lời thoại | Caption | Layout | Asset/trạng thái | Điểm vào/ra motion`. Ghi rõ đâu là timecode thật, đâu là ước tính. Mỗi asset phải có nguồn hoặc ghi “cần tạo”, và mỗi shot phải có mục đích trực quan. Ví dụ minh họa cho chủ đề khác:

| In–Out ước tính | Lời thoại | Caption | Layout | Asset/trạng thái | Motion |
|---|---|---|---|---|---|
| 00:00.00–00:01.70 | Tìm hóa đơn mãi không thấy? | Tìm hóa đơn mãi / không thấy? | Host | Ba thẻ hóa đơn chồng lệch | Thẻ vào lần lượt ngay tại “hóa đơn” |
| 00:01.70–00:04.30 | Gom hóa đơn theo tháng, rồi gắn tên khách. | Gom theo tháng → Gắn tên khách (hai nhịp) | Host | Thư mục tháng và nhãn khách | Giữ thư mục, thêm nhãn theo lời |

Trước khi giao hoặc xuất: xem không tiếng để kiểm tra mạch hình và độ đọc; nghe riêng để bắt lỗi lời/nhạc; xem lại chữ, dấu, mép cutout, điểm hit của đồ họa và vùng an toàn. Nếu render, mặc định gợi ý **1080×1920, 30 fps, H.264 + AAC**, kiểm tra thông số file xuất và nói rõ phần nào chưa được xem/nghe lại.

- **Funny gags (only when the user asks for them):** never add them on your own. When asked, the host's head can do any of 12 gags over this style's own page and colours: kick or spin as a chapter transition; bonk, punch, anvil; squeeze, hearts, love-eyes, kiss; shock, peek, dance. Use `<ROOT>/.claude/skills/my-style-funny-face/tools/add_gags.py` (gag menu and doses per video type: "Gags inside another style" in that skill). Set `--gag-1/2/3/love/ink` to this style's colours. Sounds are quiet by default (master volume 0.45).
