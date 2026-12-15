---
name: footage-director
description: Nhận, phân loại và lồng ghép thông minh nhiều loại footage (A-roll, B-roll, quay màn hình, cảnh sản phẩm, stock, video AI, phong cách cinematic) cho video dọc kiểu giải thích. Dùng khi người dùng bắt đầu một video mới, thả footage vào thư mục inbox, nhờ sắp xếp hoặc phân loại footage, hỏi nên chèn cảnh nào vào đâu, muốn thêm B-roll, cảnh minh họa, quay màn hình hay cảnh sản phẩm vào video nói, hoặc cần lập storyboard có cột footage — kể cả khi họ không nói chữ "footage" mà chỉ nói "dựng video từ mấy clip này", "chèn hình minh họa", "ghép cảnh".
---

# Footage Director

Lời nói của A-roll là trục thời gian. Mọi loại footage khác là **bằng chứng** cho câu đang nói: chỉ xuất hiện khi lời nhắc tới nó, rồi nhường lại cho người dẫn. AI chỉ lồng ghép linh hoạt được khi biết rõ mình đang có gì, nên mọi dự án đi qua một thư viện có mô tả (`manifest.csv`) trước khi dựng.

Đọc [luật chọn và trình bày footage](references/footage-rules.md) trước khi lập storyboard. Phần phong cách hình (nền giấy, caption, host) theo skill `my-style-paper-host`; phần dựng theo `hyperframes`.

## Cấu trúc thư mục

```
<ROOT>\
├── library/                 footage dùng chung nhiều video (stock, b-roll chung, logo, nhạc)
│   └── manifest.csv
└── projects/<ten-video>/
    ├── inbox/               người dùng thả mọi thứ vào đây, không cần đặt tên
    ├── footage/
    │   ├── a-roll/  b-roll/  screen/  product/  stock/  ai/
    │   ├── _sheets/         lưới khung hình để xem nội dung
    │   └── manifest.csv
    ├── storyboard.md
    └── hf/                  dự án HyperFrames
```

Loại footage là **nguồn**: `a-roll`, `b-roll`, `screen`, `product`, `stock`, `ai`. “Cinematic” là **phong cách**, ghi ở cột `style`, không phải thư mục. “Raw” là trạng thái chưa xử lý, không phải loại.

## Quy trình

### 1. Nhận footage

Chạy script quét. Nó đo thông số, tạo lưới khung hình và thêm dòng nháp vào manifest; dòng đã có được giữ nguyên.

```powershell
python "<ROOT>\.claude\skills\footage-director\scripts\scan_footage.py" "<ROOT>\projects\<ten-video>"
```

Script đọc `inbox/` và mọi thư mục con của `footage/`, nên chạy lại sau khi thêm file là an toàn.

### 2. Phân loại

- Mở từng lưới trong `footage/_sheets/` và xem thật, không đoán theo tên file.
- Điền `type`, `description` (một câu: thấy gì, ai làm gì), `keywords`, `usable_in`/`usable_out` (bỏ đoạn rung, lộn, chờ), `tone`, `style`.
- Chuyển file vào `footage/<type>/` và sửa cột `file`. Không đổi tên file gốc để còn truy ngược.
- Clip có lời nói: chép lời bằng skill `whisper-cpp` (tiếng Việt), lưu cạnh file.
- Gửi người dùng **bảng phân loại ngắn**; clip nào không chắc thì hỏi, ví dụ cảnh tay cầm sản phẩm là `product` hay `b-roll`.

### 3. Tìm chỗ thiếu

So kịch bản hoặc transcript với manifest. Với mỗi ý cần hình mà chưa có footage:

1. Tìm trong `library/manifest.csv`.
2. Đề xuất người dùng **tự quay** hoặc gửi đồ thật (ảnh sản phẩm, quay màn hình). Đồ thật luôn thắng.
3. Mới đến stock hoặc video AI, và hỏi trước vì có thể tốn phí hoặc cần giấy phép.
4. Cuối cùng là đồ họa vẽ bằng code, ghi rõ là minh họa.

### 4. Lập storyboard có cột footage

```
| In–Out | Lời thoại | Caption | Footage (id + đoạn) | Trình bày | Âm thanh |
```

- Gắn footage vào **cụm lời**, không vào giây đều đặn.
- Ghi rõ timecode nào là thật (từ transcript), timecode nào là ước tính.
- Người dùng duyệt bảng này trước khi dựng. Đổi bảng rẻ hơn nhiều so với render lại.

### 5. Chuẩn hóa trước khi ghép

Footage từ nhiều nguồn trông rời rạc chủ yếu vì lệch kỹ thuật và màu, không phải vì nội dung. Dùng skill `ffmpeg-skill` cho các thao tác này (cắt khoảng lặng, reframe, chuẩn hóa âm lượng, kiểm tra thông số xuất); nó chạy trên máy và tự kiểm tra kết quả.

- 30 fps, keyframe dày `-g 30` để HyperFrames tua không đứng hình.
- Nguồn ngang vào khung dọc: đặt thành thẻ nổi hoặc crop vào vùng có chủ đích. Không kéo giãn, không dùng nền mờ phóng to.
- Màu: áp một tông chung cho stock và video AI bằng `npx hyperframes media-treatment` (xem skill `media-use`), không dùng CSS filter.
- Giữ file gốc độ phân giải cao nhất có được; chỉ hạ khi render.

### 6. Dựng và kiểm tra

Dựng theo `hyperframes`. Trước khi giao, rà [danh sách kiểm tra](references/footage-rules.md#danh-sách-kiểm-tra) và nói rõ phần nào chưa xem hoặc chưa nghe lại.
