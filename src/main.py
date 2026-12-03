"""Ứng dụng quản lý điểm học tập đọc dữ liệu từ file CSV."""

import csv
from pathlib import Path


def doc_du_lieu(duong_dan):
    """Đọc và kiểm tra dữ liệu sinh viên từ CSV."""
    duong_dan = Path(duong_dan)
    if not duong_dan.is_file():
        raise FileNotFoundError(f"Không tìm thấy tệp dữ liệu: {duong_dan}")

    danh_sach = []
    with duong_dan.open("r", newline="", encoding="utf-8-sig") as tep:
        reader = csv.DictReader(tep)
        cot_bat_buoc = {"ma_sv", "ho_ten", "diem_python", "diem_cSDL"}
        if not reader.fieldnames or not cot_bat_buoc.issubset(set(reader.fieldnames)):
            raise ValueError("Tệp CSV thiếu một hoặc nhiều cột bắt buộc.")

        for so_dong, dong in enumerate(reader, start=2):
            try:
                ma_sv = (dong.get("ma_sv") or "").strip()
                ho_ten = (dong.get("ho_ten") or "").strip()
                if not ma_sv or not ho_ten:
                    raise ValueError("Mã sinh viên và họ tên không được để trống.")

                diem_python = float(dong["diem_python"])
                diem_csdl = float(dong["diem_cSDL"])
                if not (0 <= diem_python <= 10 and 0 <= diem_csdl <= 10):
                    raise ValueError("Điểm phải nằm trong khoảng từ 0 đến 10.")

                danh_sach.append({
                    "ma_sv": ma_sv,
                    "ho_ten": ho_ten,
                    "diem_python": diem_python,
                    "diem_cSDL": diem_csdl,
                    "diem_trung_binh": tinh_diem_trung_binh(diem_python, diem_csdl),
                })
            except (TypeError, ValueError, KeyError) as loi:
                raise ValueError(f"Dữ liệu không hợp lệ tại dòng {so_dong}: {loi}") from loi

    if not danh_sach:
        raise ValueError("Tệp CSV chưa có dữ liệu sinh viên.")
    return danh_sach


def tinh_diem_trung_binh(diem_python, diem_csdl):
    """Tính điểm trung bình của hai môn."""
    return (float(diem_python) + float(diem_csdl)) / 2


def xep_loai(diem_trung_binh):
    """Xếp loại học tập theo thang điểm trong đề bài."""
    diem = float(diem_trung_binh)
    if diem >= 8.0:
        return "Giỏi"
    if diem >= 6.5:
        return "Khá"
    if diem >= 5.0:
        return "Trung bình"
    return "Yếu"


def tao_bao_cao(danh_sach):
    """Tạo nội dung báo cáo thống kê."""
    diem_cao_nhat = max(sv["diem_trung_binh"] for sv in danh_sach)
    sinh_vien_cao_nhat = [
        sv for sv in danh_sach
        if sv["diem_trung_binh"] == diem_cao_nhat
    ]

    dong = [
        "BAO CAO QUAN LY DIEM HOC TAP",
        "=" * 72,
        f"{'Ma SV':<10} {'Ho ten':<20} {'Python':>8} {'CSDL':>8} {'Trung binh':>12} {'Xep loai':>12}",
        "-" * 72,
    ]
    for sv in danh_sach:
        dong.append(
            f"{sv['ma_sv']:<10} {sv['ho_ten']:<20} "
            f"{sv['diem_python']:>8.1f} {sv['diem_cSDL']:>8.1f} "
            f"{sv['diem_trung_binh']:>12.2f} {xep_loai(sv['diem_trung_binh']):>12}"
        )
    dong.extend([
        "-" * 72,
        f"Tong so sinh vien: {len(danh_sach)}",
        f"Diem trung binh cao nhat: {diem_cao_nhat:.2f}",
        "Sinh vien dat ket qua cao nhat:",
    ])
    for sv in sinh_vien_cao_nhat:
        dong.append(f"- {sv['ma_sv']} - {sv['ho_ten']}")
    return "\n".join(dong) + "\n"


def main():
    """Điểm bắt đầu của chương trình."""
    goc_du_an = Path(__file__).resolve().parent.parent
    tep_du_lieu = goc_du_an / "data" / "sinhvien.csv"
    tep_bao_cao = goc_du_an / "result" / "baocao.txt"

    try:
        danh_sach = doc_du_lieu(tep_du_lieu)
        noi_dung = tao_bao_cao(danh_sach)
        print(noi_dung)
        tep_bao_cao.parent.mkdir(parents=True, exist_ok=True)
        tep_bao_cao.write_text(noi_dung, encoding="utf-8")
        print(f"Đã lưu báo cáo tại: {tep_bao_cao}")
    except (FileNotFoundError, ValueError) as loi:
        print(f"Lỗi: {loi}")


if __name__ == "__main__":
    main()
