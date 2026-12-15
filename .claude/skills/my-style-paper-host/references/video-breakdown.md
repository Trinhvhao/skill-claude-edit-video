# Phân tích video tham chiếu: Paper Motion Explainer

Nguồn: `<ROOT>/styles/paper-host/refs/tiktok-7703932020560235784.mp4`. File đọc được: **58,91 giây; 576×1024 (9:16); 30 fps; H.264; audio AAC stereo 44,1 kHz**. Phân tích bằng frame lấy mẫu 0,5–2 giây ở các đoạn, ảnh chi tiết tại 14,2 giây và phép dò thay đổi ảnh. Khoảng thời gian dưới đây chỉ gần đúng, không phải EDL. Không suy ra font, trình dựng hoặc đường cong keyframe chính xác từ file xuất.

## Mạch dựng

| Mốc (xấp xỉ) | Thấy trong video | Nguyên tắc rút ra |
|---|---|---|
| 0:00–0:08 | Ba thumbnail dạng điện thoại, thẻ hướng dẫn xuất từng hàng, preview bốn bước, cửa sổ chat và thư mục xanh. Host cutout mở đầu ngay trên nền sáng. | Nêu ví dụ trước, chỉ ra điều còn thiếu, cho thấy lộ trình và đạo cụ chính. |
| 0:08–0:23.5 | “Bước 1. Chuẩn bị”: icon ứng dụng, thư mục cha mở ra thành ba thư mục con; có đoạn bỏ host để sơ đồ/UI chiếm khung, rồi host trở lại cùng mockup laptop. | Giữ tiêu đề chương ổn định và thay trạng thái đồ họa theo lời. Sơ đồ cần đọc thì nhường chỗ cho sơ đồ. |
| 0:23.5–0:28.5 | “Bước 2. Cài công cụ”: dãy icon, danh sách link, cửa sổ prompt và dấu kiểm. | Biến lời hướng dẫn thành chuỗi trạng thái: công cụ → tài liệu → thao tác → xác nhận. |
| 0:28.5–0:41.5 | “Bước 3. Tìm phong cách”: ví dụ creator khác và video của chính mình; nhóm ảnh nối bằng đường chấm, bản phân tích có dấu duyệt, rồi mô hình lưu thành Skill. | Phân biệt các lựa chọn bằng cùng một hệ thẻ; ngoại cảnh đồ họa giữ nhiệm vụ giải thích chứ không chỉ trang trí. |
| 0:41.5–0:53 | “Bước 4. Quay và edit”: clip quay gốc, cửa sổ nhập yêu cầu, timeline cắt khoảng lặng, thêm lớp nhạc/motion, storyboard và hộp góp ý. | Cho xem quy trình bằng hình trạng thái trước/sau; dùng insert lớn cho phần storyboard. |
| 0:53–0:56.5 | Tái dùng thư mục xanh, gom bốn bước vào một sơ đồ rồi hiện trang hướng dẫn. | Chốt bằng việc đưa đạo cụ cũ trở lại với ý nghĩa mới: tập hợp lại cả quy trình. |
| 0:56.5–0:58.91 | Host quay lại; thẻ follow và ô mô phỏng nhập từ khóa bình luận. | Giữ CTA dễ hiểu, minh họa hành động ngay trên màn hình. |

## Style nhìn thấy

- **Bố cục 3 tầng:** tiêu đề và đạo cụ ở trên, caption ngang giữa, người dẫn tách nền neo dưới khung. Ở các insert đủ lớn, người dẫn biến mất và caption hạ xuống, tạo thêm chỗ cho tài liệu.
- **Thiết kế:** trắng ngà hơi lạnh, vân mịn, chữ sans đen đậm, màu gạch nung cho số bước/nhãn/từ nhấn, xanh lam thư mục là đạo cụ lặp. Mẫu pixel nền ở 14,2 giây nằm khoảng RGB `(244,245,239)`–`(249,250,244)` tại các điểm lấy mẫu; màu trong Skill là gợi ý tái tạo, không phải bảng màu gốc.
- **Độ sâu:** đổ bóng mềm, thẻ hơi nghiêng, các lớp screenshot xếp chồng. Dấu kiểm, pill, mũi tên chấm, và nhãn nhỏ tạo thứ tự đọc. Nhiều cửa sổ UI là đạo cụ diễn giải; không cần đọc toàn bộ chữ trong thumbnail.
- **Nhịp:** caption đổi theo cụm ngắn, đổi nhanh hơn đồ họa. Đồ họa có thể ở lại qua nhiều caption và chỉ thêm nhánh/nhãn/checkmark. Các frame quanh điểm chuyển có trạng thái mờ/bán trong suốt; frame mẫu không đủ để khẳng định easing chính xác. Dò ảnh cho thấy các thay đổi mạnh ở khoảng 20,90 s, 38,60 s và 48,73 s; đây không phải toàn bộ điểm cắt hay ranh giới chương.
- **Âm thanh:** xác nhận có track AAC; phép đo toàn track báo mean −15,9 dB và peak xấp xỉ 0 dBFS. Không nghe trực tiếp trong phiên phân tích, nên không xác nhận BPM, nhạc nền, SFX hay âm lượng từng lớp. Các lời khuyên mix trong Skill là mặc định để dựng mới, không phải kết luận về clip.
