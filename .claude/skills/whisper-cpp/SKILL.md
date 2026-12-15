---
name: whisper-cpp
description: Chạy Whisper.cpp cục bộ để chuyển lời thoại video thành transcript hoặc phụ đề SRT/VTT có mốc thời gian, đặc biệt với tiếng Việt.
---

# Whisper.cpp

Skill cục bộ, tham chiếu [Whisper.cpp upstream](https://github.com/ggml-org/whisper.cpp).

## Trên máy này (đã kiểm chứng 2026-12-03)

`whisper-cli` **không** nằm trên PATH. Dùng đường dẫn đầy đủ:
- Binary: `<ROOT>/tools/runtime/whisper-v183-download/unpacked/Release/whisper-cli.exe` (whisper.cpp v1.8.3, CPU)
- Model: `<ROOT>/tools/runtime/whisper-v183-download/small-q5-verified.bin` (mặc định, tiếng Việt tốt) · `<ROOT>/tools/runtime/whisper-v183-download/base-q5-verified.bin` (nhanh hơn, kém hơn)
- Audio vào: WAV mono 16 kHz (`ffmpeg -i in.mp4 -ar 16000 -ac 1 audio16k.wav`, ffmpeg ở `<ROOT>/tools/runtime/bin`)

```bash
W="<ROOT>/tools/runtime/whisper-v183-download"
"$W/unpacked/Release/whisper-cli.exe" -m "$W/small-q5-verified.bin" -f audio16k.wav -l vi -osrt -otxt -of transcript      # theo câu
"$W/unpacked/Release/whisper-cli.exe" -m "$W/small-q5-verified.bin" -f audio16k.wav -l vi -oj -ml 1 -of transcript_words  # mốc từng từ (JSON)
```
- Model small chạy khoảng 0,5–0,7 lần thời lượng audio trên CPU máy này; video > 30 s nên chạy nền.
- `-l auto` khi không chắc ngôn ngữ (video tham khảo tiếng Anh).
- Tên riêng tiếng Anh trong lời Việt hay bị nghe sai ("Claude" → "Cloud", "DeepSeek" → "Nipstick", "GitHub" → "kết hấp"): luôn soát tay trước khi làm caption.

## Quy trình

1. Xác minh `whisper-cli --help` và file model có sẵn. Nếu chưa có, báo thiếu binary hay model; dùng nguồn chính thức khi người dùng yêu cầu cài. Chọn model multilingual (`base`, `small`, …), không chọn bản `.en` cho tiếng Việt.
2. Dùng skill `ffmpeg-skill` để chuyển audio thành WAV PCM s16le, mono 16 kHz. Nếu đã cắt trước khi nhận dạng, ghi mốc offset; nếu timeline đã cắt nhiều đoạn, nhận dạng trên audio bản dựng hoặc lập bảng remap.
3. Ví dụ: `whisper-cli -m "models/ggml-small.bin" -f "speech.wav" -l vi -osrt -of "captions-raw"`. Kiểm tra `--help` trên bản cài trước khi dùng thêm `-ovtt` hoặc `-oj`.
4. Soát tên riêng, dấu tiếng Việt và các đoạn im lặng bị nhận nhầm. SRT gốc thường theo đoạn, không mặc định đó là timestamp từng từ. Nếu dùng `my-style-paper-host`, rút mỗi caption thành cụm dễ đọc và canh lại theo lời/waveform.
5. Kiểm tra mốc tăng dần, không chồng, và cue cuối không vượt timeline. Giữ transcript thô riêng với caption biên tập; không tải audio lên dịch vụ ngoài nếu chưa được phép.
