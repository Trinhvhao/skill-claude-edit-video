# Phân tích video tham chiếu


**Nguồn:** 1 [MP4 do bạn gửi](refs/tiktok-7703932020560235784.mp4), trùng SHA-256 với bản trước. Dài **58,91 s**, **576×1024**, **30 fps**. Không dùng yt-dlp vì không có URL và file đã có; chưa đủ dữ liệu để kết luận điểm chung *giữa nhiều video*. Dưới đây là các mô-típ lặp *trong một video*.

| Hạng mục | Quan sát / phép đo |
|---|---|
| Caption | Sans đậm, không viền dày, căn giữa. Ở ảnh 14,2 s, chữ “ba thư mục con” có chiều cao phần mực khoảng 35–40 px trên canvas rộng 576 px; đây không phải cỡ font trong dự án gốc. Tâm caption gần **50% H** khi có host và **77% H** trong insert đồ họa lớn. Một cụm giữ khoảng 0,4–1,2 s trong hook; phần thân không cố định. Không xác định được font chính xác từ MP4. |
| Màu | Trắng ngà nhạt/vân mịn, chữ gần đen. Màu gạch nung chủ yếu nhấn **“Bước N.”**, badge/trạng thái như “Chưa ưng”, và từ khóa **“editor”** ở CTA. “Claude Code” trong caption hook vẫn đen; icon đi cùng tạo điểm nhấn riêng. |
| Nhịp và zoom | Ba thay đổi hình mạnh khoảng **20,90 s**, **38,60 s**, **48,73 s** theo FFmpeg ngưỡng 0,27. Đó không phải toàn bộ cut: lớp đồ họa đổi ngay trong một layout tĩnh và caption có timeline riêng. Trong các khung lấy mẫu, chưa thấy zoom toàn khung rõ rệt theo nhịp; hiệu ứng nổi bật hơn là thu/phóng đạo cụ và chuyển sang insert lớn. Không gán đổi cỡ đồ họa thành zoom camera. |
| Motion, hình chèn | Thumbnail, thẻ danh sách, cửa sổ UI, thư mục, sơ đồ, timeline, storyboard; các hàng/nhánh/dấu kiểm xuất hiện theo ý nói. Không thấy emoji kiểu reaction lặp trong các khung kiểm tra; dấu kiểm và icon có chức năng chỉ trạng thái. |
| Âm thanh | Đo FFmpeg EBU R128 trên **bản mix đã nén**: **−13,1 LUFS-I**, **LRA 1,7 LU**, **true peak +0,1 dBTP**. Không tách được từ phép đo này đâu là nhạc/giọng/SFX, BPM hay gain từng lớp; các lớp âm chưa được xác nhận bằng nghe trực tiếp trong phiên. |

### Hook: 0,0–3,0 s

Xem [caption đối chiếu từng 0,2 giây](HOOK-COMPARISON.md). Chữ trong bảng được đọc từ hình, không suy ra từ transcript máy.

| Mốc lấy mẫu | Hình và caption | Tác dụng |
|---|---|---|
| 0,0–0,4 | Host đã ở dưới; ba thumbnail nổi dần trong nửa trên. Caption mở bằng “Ai cũng đang edit”. | Có ví dụ ngay, không chờ màn logo. |
| 0,6–1,2 | Giữ bộ thumbnail khi đổi sang “video bằng”; icon công cụ vào khoảng 1,0 s, sau đó thấy caption “Claude Code”. | Caption nói tên; icon xác nhận bằng hình. |
| 1,4–1,8 | Caption chuyển “nhưng chẳng ai chỉ”; thumbnail nhường chỗ cho tấm hướng dẫn. Hàng đầu xuất hiện khoảng 1,8 s. | Tạo khoảng trống thông tin, đưa lời hứa vào hình. |
| 2,0–3,0 | Các hàng lần lượt hiện; chuyển từ “bạn từng bước cả” sang nhịp dẫn nhập và thẻ bước đầu. | Báo trước đây là quy trình có cấu trúc. |

**Chép lời:** Whisper.cpp chạy cục bộ với tiếng Việt. [SRT thô (model small)](transcript-small.srt) chi tiết hơn lần chạy base, nhưng vẫn nhận sai tên công cụ (ví dụ `clock code`), có cue 0 ms và có mốc lệch với hình. Không dùng trực tiếp làm phụ đề. Phần hook đã đối chiếu bằng chữ hiển thị trong video; đây không phải bản soát lời bằng tai.

### Độ dài các khối hình tiêu biểu

Mốc dưới là **ước lượng theo frame quan sát**, không phải danh sách từng cut. Xem thêm [timeline theo chương](../.claude/skills/my-style-paper-host/references/video-breakdown.md).

| Khoảng | Dài khoảng | Cách đổi hình |
|---|---:|---|
| 0,0–1,4 s | 1,4 s | Cụm thumbnail + icon vào thêm; host giữ vị trí. |
| 1,4–2,8 s | 1,4 s | Tấm checklist vào, lần lượt thêm hàng. |
| ~13–18 s | ~5 s | Thư mục cha, đường nhánh, thư mục con; giữ một sơ đồ qua nhiều cụm thoại. |
| ~19–20,9 s | ~2 s | Cửa sổ UI chiếm chỗ host; trả về layout host + laptop quanh 20,9 s. |
| ~46–48,7 s | ~2,7 s | Timeline đổi từ khoảng lặng sang các lớp bổ sung. |
| ~48,7–53 s | ~4,3 s | Storyboard chiếm khung; thêm trạng thái duyệt/góp ý. |

Đối chiếu hình: [lưới hook, mỗi 0,2 s](analysis/brand-hook.jpg) · [lưới điểm đổi bố cục](analysis/brand-detail.jpg).
