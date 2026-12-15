# Luật chọn và trình bày footage

Mục lục: [Chọn loại](#chọn-loại-theo-lời-nói) · [Thứ tự nguồn](#thứ-tự-ưu-tiên-nguồn) · [Nhịp](#nhịp-và-mật-độ) · [Trình bày trong khung dọc](#trình-bày-trong-khung-91x16) · [Âm thanh](#âm-thanh) · [Từng loại](#lưu-ý-theo-từng-loại) · [Kiểm tra](#danh-sách-kiểm-tra)

## Chọn loại theo lời nói

Câu hỏi đặt cho mỗi cụm lời: *người xem cần **thấy** gì để tin câu này?*

| Lời nói đang… | Dùng trước | Nếu không có |
|---|---|---|
| Mô tả một thao tác trên app hay web | `screen`, phóng vào đúng chỗ thao tác | Mô phỏng giao diện bằng code, ghi rõ là mô phỏng |
| Nhắc tới sản phẩm, chất liệu, chi tiết | `product` | Ảnh sản phẩm + chuyển động nhẹ |
| Đưa ra kết quả, con số, trước/sau | `screen` hoặc `product` cho thấy kết quả thật | Đồ họa số liệu |
| Nêu khái niệm trừu tượng (“nhanh”, “xịn”, “rối”) | Đồ họa hoặc `b-roll` ẩn dụ | `stock`, rồi `ai` |
| Cần không khí, chuyển chương, nghỉ nhịp | `b-roll` phong cách cinematic | `stock`, rồi `ai` |
| Mở hook, chuyển ý, kết, kêu gọi hành động | `a-roll`, thấy rõ mặt người dẫn | — |
| Kể trải nghiệm cá nhân, cảm xúc | `a-roll` cận hơn | `b-roll` người dẫn đang làm việc đó |

Khi lời nói không cần hình chứng minh, **giữ người dẫn**. Chèn hình cho có làm người xem mất mạch.

## Thứ tự ưu tiên nguồn

1. Đồ thật của người dùng: `screen`, `product`.
2. `b-roll` tự quay.
3. Footage trong `library/`.
4. `stock` có giấy phép rõ.
5. `ai` (video do AI tạo).
6. Đồ họa vẽ bằng code.

Video tham chiếu thuyết phục chính vì dùng màn hình, logo và thumbnail thật. Đi xuống danh sách này là chấp nhận mất độ tin; nói với người dùng khi phải đi xuống.

## Nhịp và mật độ

- Một insert dài **1–4 giây**; màn hình cần đọc chữ được giữ tới 5–6 giây.
- Người dẫn quay lại khung ít nhất mỗi **8–10 giây**, và luôn có mặt ở hook, chỗ chuyển ý, phần kết.
- **Một ý, một cụm hình.** Trong cùng một ý, giữ bố cục và thêm phần tử theo lời; chỉ đổi cảnh khi câu chuyển ý.
- Không đặt hai nguồn “ngoại lai” (`stock`, `ai`) liền nhau: dễ lộ cảm giác ghép.
- Hook 0–3 giây: cho thấy **kết quả** hoặc ví dụ ngay, không mở bằng logo hay màn chờ.
- Cắt theo điểm chuyển ý hoặc cuối câu, không cắt giữa từ. Jump cut của A-roll nên được che bằng insert.

### Ba cách xử lý mỗi đoạn lời

Chia transcript theo câu hoặc vế câu, gán mỗi đoạn một chữ cái và một câu lý do:

- **A · Người dẫn:** chỉ host. Cho câu mở, ý kiến riêng, câu chuyện, cảm xúc, lời kêu gọi, câu kết.
- **B · Lớp phủ:** host vẫn thấy, thêm một thứ cụ thể (từ khóa, con số, icon, danh sách mọc dần), tránh vùng mặt.
- **C · Che khung:** cảnh đồ họa hoặc footage che hẳn host, giọng vẫn chạy. Cho số liệu, so sánh, quy trình, giao diện, thứ có từ ba phần trở lên.

Nhịp: mở và kết bằng A; A không dài quá ~8 s; mỗi đoạn C dài 3–8 s; trở lại A giữa hai đoạn C để không thành trình chiếu có lồng tiếng. Ít cách xử lý rõ ràng tốt hơn đổi liên tục. Thời điểm của từng phần tử (dẫn trước, khớp từ, chờ lộ): xem `my-style-paper-host/references/borrowed-techniques.md`.

## Trình bày trong khung 9:16

| Kiểu | Khi dùng | Cách làm |
|---|---|---|
| **Thẻ nổi trên nền giấy** (mặc định) | Insert ngắn khi người dẫn vẫn ở dưới | Footage trong thẻ bo góc, bóng mềm, dải 20–46% H; host và caption giữ chỗ |
| **Chiếm khung** | Màn hình cần đọc, cảnh sản phẩm đẹp, chuyển chương | Ẩn host, caption xuống ~77% H, giọng vẫn chạy |
| **Phóng vùng** | Quay màn hình ngang | Crop hoặc phóng vào đúng nút, ô, kết quả đang nói; không đưa nguyên desktop nhỏ xíu |
| **Chia đôi trên–dưới** | So sánh trước/sau, hai công cụ | Hai thẻ cùng cỡ, nhãn ngắn |
| **Ảnh trong ảnh** | Người dẫn phản ứng với footage dài | Host góc dưới, footage chiếm phần còn lại |

Nguồn ngang (16:9) không bao giờ kéo giãn hoặc phủ nền mờ phóng to; chọn thẻ nổi hoặc phóng vùng.

## Âm thanh

- Giọng A-roll chạy liền qua insert (J-cut/L-cut). Người xem nghe liền thì không thấy bị cắt.
- Âm gốc của `b-roll`, `product`, `stock`: tắt, hoặc để khoảng −18 dB dưới giọng nếu tiếng đó có ý nghĩa (tiếng xịt nước hoa, tiếng gõ phím).
- `screen`: tắt tiếng hệ thống trừ khi tiếng đó là nội dung.
- Mức mix cuối khoảng −14 đến −13 LUFS, đỉnh dưới −1 dBTP.

## Lưu ý theo từng loại

- **A-roll:** giữ bản gốc độ phân giải cao; tách nền bằng model cục bộ; nếu viền tóc hoặc tay lỗi thì crop có chủ đích thay vì để quầng.
- **Screen:** che email, khóa API, tên khách, số tài khoản trước khi dùng. Tăng cỡ con trỏ hoặc vẽ vòng nhấn chỗ bấm.
- **Product:** ánh sáng và tông phải khớp brand; không dùng footage của hãng khác như thể là sản phẩm của người dùng.
- **Stock:** ghi nguồn và giấy phép vào manifest trước khi dùng; tránh cảnh “văn phòng cười nói” chung chung.
- **AI:** chỉ dùng cho không khí hoặc ẩn dụ; **không** dùng để mô tả hình dáng, tính năng hay kết quả thật của sản phẩm, vì người xem sẽ hiểu đó là thật. Ghi công cụ và prompt vào manifest.
- **Cinematic:** là phong cách; dùng tiết chế ở chỗ nghỉ nhịp, không để lấn nội dung hướng dẫn.

## Danh sách kiểm tra

- [ ] Mỗi insert trả lời được: nó chứng minh câu nào?
- [ ] Không đoạn nào quá 10 giây không thấy người dẫn (trừ đoạn màn hình cần đọc).
- [ ] Không có hai nguồn ngoại lai liền nhau.
- [ ] Footage ngang không bị kéo giãn hay phủ nền mờ.
- [ ] Màu stock/AI đã chỉnh cùng tông với footage chính.
- [ ] Thông tin nhạy cảm trên màn hình đã che.
- [ ] Stock có giấy phép; footage AI không giả làm sản phẩm thật.
- [ ] Giọng liền mạch qua các insert; mức mix −14 đến −13 LUFS.
- [ ] Đã xem không tiếng để kiểm tra mạch hình, và nghe riêng để kiểm tra tiếng.
