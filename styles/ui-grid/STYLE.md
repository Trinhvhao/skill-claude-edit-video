# Style: UI explainer không lộ mặt

**Nguồn:** 3 video Instagram trong [refs/](refs/) (720×1280, 30 fps): `ref-1` quy trình 6 bước (83,7 s), `ref-2` danh sách 5 plugin (66,4 s), `ref-3` danh sách 17 hiệu ứng (25,0 s). Lưới khung hình, transcript và số đo ở [analysis/](analysis/).

**Dùng cho:** hướng dẫn công cụ hoặc phần mềm, danh sách “N thứ nên dùng”, quy trình nhiều bước. Hợp khi nội dung là **thao tác và giao diện**, không phải con người.

**Không dùng cho:** câu chuyện cá nhân, review cảm xúc, sản phẩm vật lý cần ánh sáng đẹp.

## Ý tưởng cốt lõi

Một **trang giấy kẻ ô liên tục**, không cắt cảnh. Lời nói gọi tên thứ gì thì thứ đó **mọc ra trên trang** dưới dạng mockup giao diện, sơ đồ, nhãn. Người dẫn chỉ là một avatar nhỏ ở góc, nên người xem nhìn vào nội dung chứ không nhìn người.

## Số đo (cả 3 video)

| Hạng mục | Đo được | Ý nghĩa |
|---|---|---|
| Cắt cảnh mạnh | 0 / 2 / 6 lần | Gần như không cắt: mọi thay đổi xảy ra **trong** một trang |
| Khoảng lặng > 0,35 s | 0 ở cả 3 | Mọi chỗ ngập ngừng đã bị cắt sạch |
| Tốc độ nói | 3,6 / 2,9 / 2,0 từ/giây | Rất nhanh với hướng dẫn, chậm hơn với danh sách |
| Từ đầu tiên | 0,03–0,09 s | Nói ngay từ frame đầu |
| Âm lượng | −14,1 LUFS cả 3, LRA ~2 | Mix nén chặt, đều |
| Nền âm | không lúc nào dưới −45 dB | Nhạc nền nhẹ chạy liên tục dưới giọng |

## Bố cục (canvas 1080×1920)

| Vùng | Vị trí | Nội dung |
|---|---|---|
| Thanh tiến trình | 3–5% H | `ref-2`: tab chương `01 OMNIROUTE ✓ 02 SUPERPOWERS …` chữ mono nhỏ, gạch xanh dưới chương đang nói. `ref-1`: đường dọc bên trái lớn dần xuống, kèm nhãn chương |
| Caption | tâm ~13–15% H | Một dòng, căn giữa |
| Thẻ tiêu đề chương | ~22–26% H | Viên thuốc viền đen dày: icon + tên lớn + dòng mono nhỏ màu xanh (`PLUGIN 02 · AGENTIC SKILLS`) |
| Vùng minh họa | 30–75% H | Mockup cửa sổ, sơ đồ nút, thẻ, cây thư mục, số lớn |
| Avatar | góc dưới, ~85–88% H | Hình tròn viền xanh mảnh, miệng mấp máy, nét nguệch ngoạc xanh cạnh bên khi đang nói |

## Chữ

- **Caption:** sans mảnh vừa (kiểu Inter/Geist, weight 400–500), ~52–58 px ở 1080 px ngang. Chữ **hiện từng từ** với hiệu ứng mờ sang rõ. **Từ đang nói màu đen, từ đã nói chuyển xám nhạt.** Một dòng 1–5 từ, đổi dòng ở cuối cụm nghĩa.
- **Từ khóa:** in nghiêng **serif** (kiểu Instrument Serif / Newsreader Italic), lớn hơn ~10%, nằm trong **khung chọn kiểu Figma**: nền xanh rất nhạt, viền xanh 2 px, chấm vuông ở góc. Mỗi câu tối đa một từ khóa.
- **Nhãn kỹ thuật:** mono (JetBrains Mono / IBM Plex Mono) chữ hoa nhỏ, giãn chữ, màu xanh.
- **Tiêu đề danh sách** (`ref-3`): con số xanh + chữ đen đậm, một từ in nghiêng serif.

## Màu

| Vai trò | Gợi ý |
|---|---|
| Nền | trắng `#FBFBFA` + lưới ô ~44 px, nét `#E8E8E6` 1 px |
| Mực | `#111111`, caption đã nói `#B5B5B5` |
| Nhấn | xanh dương `#2F63F5` (nhãn, khung chọn, đường nối, tiến trình) |
| Cảnh báo | đỏ `#E5484D` (“Limit reached”, lỗi bảo mật) |
| Thành công | xanh lá `#2FA35A` (dấu tick, “patched”) |
| Cửa sổ code | nền `#111214`, chữ mono sáng |

## Đồ họa

- **Cửa sổ ứng dụng giả lập:** bo 14–18 px, ba chấm đỏ-vàng-xanh, tên file ở thanh trên, bóng rất mềm. Nội dung là hàng, tick, thanh tiến độ, đổi trạng thái theo lời (`building…` → tick xanh).
- **Sơ đồ nút:** icon công cụ trong ô vuông bo góc ở giữa, các công cụ khác nối bằng đường xanh mảnh, vòng tròn nét đứt làm quỹ đạo, nhãn `2/5 tools` đếm dần.
- **Số lớn:** `03`, `-65%` cỡ rất lớn, xanh, làm điểm ngắt giữa các chương.
- **Con trỏ chuột** có nhãn `you` di chuyển và bấm để chỉ thao tác.
- **Logo thật** của công cụ được nhắc tới. Không dùng ảnh minh họa chung chung.

## Chuyển động

- Không cắt cứng. Phần tử mới **trồi lên + mờ sang rõ** (0,2–0,3 s, `power3.out`), phần tử cũ **mờ và co lại** để nhường chỗ. Trang giữ nguyên.
- Mỗi cụm lời có **ít nhất một thay đổi** trên trang, thường là thêm một hàng, một nút, một tick. Nhịp thay đổi khoảng 0,6–1,5 s.
- Số đếm chạy (`1,284,069` tăng dần), thanh tiến độ chạy, trạng thái đổi màu.
- Chuyển chương: thẻ tiêu đề cũ bay ra, thẻ mới vào; thanh tiến trình tick chương cũ.

## Kịch bản

1. **Hook 0–3 s:** một sự thật gây tò mò cộng lời hứa ngắn (“Give me 60 seconds…”, “If you use X, install these five…”). Nói ngay từ frame 0.
2. **Thân:** đánh số rõ (`First / Then / Next / Last step` hoặc `First … Fifth`). Mỗi mục: **vấn đề → nó làm gì → lợi ích**, 2–4 câu ngắn.
3. **Kết:** một câu tóm (“That is the full workflow…”), rồi **CTA bình luận một từ khóa** để nhận link qua tin nhắn, rồi lời mời theo dõi kèm lý do (“next I'll show you…”).
4. Câu ngắn, không có câu đệm, không nói “hello”.

## Âm thanh

- Giọng khô, sát mic, đã cắt mọi khoảng ngập ngừng.
- Nhạc nền nhẹ đều, khoảng −25 đến −30 dB dưới giọng.
- Có thể thêm tiếng click hoặc pop rất nhẹ khi phần tử xuất hiện (chưa xác nhận bằng tai trong các video mẫu).
- Mix cuối −14 LUFS.

## Không sao chép

Avatar hoạt hình, tên tài khoản và câu chữ trong video mẫu là **nhận diện của tác giả gốc**. Khi dùng style này: dùng avatar hoặc ảnh của chính người dùng, kịch bản của người dùng, chọn màu nhấn và font gần tinh thần nhưng không giống y hệt. Mượn **cách tổ chức**, không mượn **danh tính**.
