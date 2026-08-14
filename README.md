

Tài liệu này giải thích chi tiết chức năng, cấu trúc và hướng dẫn thực thi quy trình thu thập dữ liệu qua Shodan API và xuất dữ liệu ra file CSV.

---

## 1. Tổng quan quy trình

Quy trình xử lý gồm 2 bước chính:
1. **Thu thập dữ liệu (`shodan-search=.py`)**: Đọc danh sách truy vấn từ file, gọi Shodan API để lấy thông tin các máy chủ/IP tương ứng và lưu kết quả dưới dạng JSON.
2. **Xử lý & Xuất dữ liệu (`export_data.py`)**: Đọc các file JSON đã thu thập, trích xuất các trường thông tin cần thiết và xuất ra file CSV định dạng chuẩn.

---

## 2. Yêu cầu môi trường & Thư viện

- **Python**: 3.7+
- **Các thư viện cần cài đặt**:
  ```bash
  pip install shodan numpy
