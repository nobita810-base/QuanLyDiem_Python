# QuanLyDiem_Python

Ứng dụng quản lý điểm học tập viết bằng Python 3. Chương trình đọc danh sách sinh viên từ CSV, tính điểm trung bình, xếp loại, tìm sinh viên có điểm trung bình cao nhất và lưu báo cáo.

## 1. Yêu cầu môi trường
- Ubuntu/Linux hoặc WSL2
- Python 3
- Git (để quản lý mã nguồn và đẩy lên GitHub)

## 2. Cấu trúc dự án
```text
QuanLyDiem_Python/
├── data/
│   └── sinhvien.csv
├── src/
│   └── main.py
├── tests/
│   └── test_main.py
├── result/
│   └── baocao.txt
├── README.md
├── LICENSE
└── .gitignore
```

## 3. Định dạng dữ liệu đầu vào
Tệp `data/sinhvien.csv` sử dụng UTF-8, có dòng tiêu đề:
```csv
ma_sv,ho_ten,diem_python,diem_cSDL
SV01,Nguyen An,8.0,7.5
```
Mỗi điểm phải nằm trong khoảng từ 0 đến 10.

## 4. Chạy chương trình
Từ thư mục gốc dự án:
```bash
python3 src/main.py
```
Chương trình hiển thị bảng điểm và lưu báo cáo tại `result/baocao.txt`.

## 5. Chạy kiểm thử
```bash
python3 -m unittest discover -s tests -v
```

## 6. Quy tắc tính điểm và xếp loại
- Điểm trung bình = (Điểm Python + Điểm CSDL) / 2.
- Giỏi: từ 8,0 trở lên.
- Khá: từ 6,5 đến dưới 8,0.
- Trung bình: từ 5,0 đến dưới 6,5.
- Yếu: dưới 5,0.

## 7. Thông tin tác giả
- Họ tên: [Điền họ tên]
- Mã sinh viên: [Điền mã sinh viên]
- Lớp: [Điền lớp]
