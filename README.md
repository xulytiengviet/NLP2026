# NLP2026 — Bài tổng thuật IMRaD

Dự án CVNSS4.0 · Long Ngo · [Chữ Việt Nhanh](https://chuvietnhanh.sourceforge.net/)

**v0.2:** Google Fonts (Inter, Noto Serif, Roboto Mono), giao diện đen trắng responsive; hai sơ đồ Việt hóa bằng HTML; phần thảo luận kiến trúc LLM/SLM, định vị CVNSS4.0 IR và mục VLIC 11 tầng (2026–2050). Số liệu registry và KPI thực nghiệm giữ nguyên.

Bài báo tiếng Việt, abstract tiếng Anh, kiểm kê từ Tran et al. (2026), DOI 10.1016/j.eswa.2026.132696.

- [Bài báo HTML](index.html)
- [Registry CSV](registry.csv) / [JSON](registry.json)
- [Mã kiểm tra phép đếm](verify.py)

Chạy `python verify.py` để tái tính thống kê. Không tải dữ liệu gốc, không tuyên bố hiệu năng mô hình. D/G/C/U là trạng thái nhận diện nguồn, không phải HTTP audit. Quy mô theo Bảng 17: 71 lượt/14 nhóm. Bài tổng thuật chưa qua phản biện; cần kiểm chứng giấy phép, nguồn gốc và kết quả thực nghiệm trước khi nộp công bố khoa học.

GitHub Pages: Settings → Pages → Deploy from a branch → main / (root).
