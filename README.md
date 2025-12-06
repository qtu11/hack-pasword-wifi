# 📡 WiFi Password Cracker Tool - Đánh Giá & Hướng Dẫn Sử Dụng

![QTusdev](https://files.catbox.moe/0emloz.png)

## ⚠️ CẢNH BÁO PHÁP LÝ

**Tool này chỉ dành cho mục đích:**
- ✅ Giáo dục và nghiên cứu bảo mật
- ✅ Kiểm tra bảo mật trên mạng bạn sở hữu
- ✅ Penetration testing được ủy quyền
- ❌ **KHÔNG** sử dụng để xâm nhập trái phép mạng WiFi của người khác

**Việc hack WiFi trái phép là bất hợp pháp và có thể bị truy tố theo pháp luật!**

---

## 📦 HƯỚNG DẪN TẢI VÀ CÀI ĐẶT

### Yêu Cầu Hệ Thống
- **Hệ điều hành:** Windows 10/11 (yêu cầu quyền Administrator)
- **Python:** Phiên bản 3.8 trở lên
- **Quyền truy cập:** Quyền Administrator bắt buộc

### Bước 1: Tải Tool
```bash
# Tải từ GitHub (giả sử tool được đặt trên GitHub)
git clone https://github.com/qtu11/hack-password-wifi.git
cd wifi-password-cracker
```

### Bước 2: Cài Đặt Python (Nếu chưa có)
1. Truy cập [python.org](https://www.python.org/downloads/)
2. Tải và cài đặt Python 3.8+
3. Đảm bảo chọn "Add Python to PATH" trong quá trình cài đặt

### Bước 3: Cài Đặt Thư Viện Cần Thiết
```bash
# Cài đặt các thư viện Python cần thiết
pip install -r requirements.txt
```

Nếu file requirements.txt không có, cài đặt thủ công:
```bash
pip install colorama requests
```

### Bước 4: Kiểm Tra Cài Đặt
```bash
python --version
python wifi.py --help
```

---

## 🚀 HƯỚNG DẪN CHẠY TOOL

### Cách 1: Chạy Trực Tiếp (Khuyến Nghị)
1. **Mở Command Prompt với quyền Administrator:**
   - Nhấn `Windows + X`
   - Chọn "Windows Terminal (Admin)" hoặc "Command Prompt (Admin)"
   
2. **Di chuyển đến thư mục chứa tool:**
   ```bash
   cd C:\đường\dẫn\đến\wifi-password-cracker
   ```

3. **Chạy tool:**
   ```bash
   python wifi.py
   ```

### Cách 2: Sử dụng Batch File (Dễ Dàng Hơn)
1. **Tạo file `RunAsAdmin.bat` trong thư mục tool:**
   ```batch
   @echo off
   :: Yêu cầu quyền Administrator
   >nul 2>&1 "%SYSTEMROOT%\system32\cacls.exe" "%SYSTEMROOT%\system32\config\system"
   if '%errorlevel%' NEQ '0' (
       echo Yeu cau quyen Administrator
       goto UACPrompt
   ) else ( goto gotAdmin )
   
   :UACPrompt
       echo Set UAC = CreateObject^("Shell.Application"^) > "%temp%\getadmin.vbs"
       echo UAC.ShellExecute "%~s0", "", "", "runas", 1 >> "%temp%\getadmin.vbs"
       "%temp%\getadmin.vbs"
       exit /B
   
   :gotAdmin
       if exist "%temp%\getadmin.vbs" ( del "%temp%\getadmin.vbs" )
       pushd "%CD%"
       CD /D "%~dp0"
   
   :: Chạy tool
   python wifi.py
   pause
   ```

2. **Chạy file batch:**
   - Nhấp đúp vào `RunAsAdmin.bat`
   - Cho phép quyền Administrator khi được hỏi

### Cách 3: Tạo Shortcut (Nhanh Nhất)
1. Tạo shortcut cho `wifi.py`
2. Chuột phải → Properties → Shortcut → Advanced
3. Chọn "Run as administrator"
4. OK và lưu lại

---

## 📖 HƯỚNG DẪN SỬ DỤNG CHI TIẾT

### Bước 1: Khởi Động Tool
```bash
python wifi.py
```

### Bước 2: Quét Mạng WiFi (Bắt Buộc)
1. Chọn option `[1]` để quét tất cả mạng WiFi trong phạm vi
2. Tool sẽ hiển thị danh sách các mạng WiFi có sẵn
3. Ghi lại số thứ tự của mạng muốn tấn công

### Bước 3: Chọn Phương Pháp Tấn Công
Dựa trên đánh giá dưới đây, chọn phương pháp phù hợp:
- **Người mới:** Chọn `[3]` Smart Attack hoặc `[10]` Community Password
- **Chuyên nghiệp:** Chọn `[12]` Ultimate Attack

### Bước 4: Thực Hiện Tấn Công
1. Nhập số thứ tự của mạng WiFi
2. Tool sẽ bắt đầu quá trình tấn công
3. Theo dõi tiến trình trên màn hình

### Bước 5: Xem Kết Quả
- Nếu thành công: Tool tự động kết nối WiFi
- Kết quả được lưu trong `wifi_cracking_results.txt`
- Xem lịch sử: Chọn option `[20]` trong menu

---

## 📊 ĐÁNH GIÁ TỔNG QUAN TOOL

### ✅ Điểm Mạnh

1. **Đa dạng phương pháp tấn công** (12+ phương pháp)
2. **Multi-threading** - Tăng tốc độ tấn công
3. **Stealth Mode** - Ẩn danh với MAC spoofing
4. **Safe Mode** - Không làm hư hại router
5. **Cơ sở dữ liệu mật khẩu chia sẻ** - Cộng đồng
6. **Hỗ trợ đa ngôn ngữ** (Việt, Anh, Trung, Hàn, Thái, Nga)
7. **Tự động lưu kết quả** thành công
8. **Tối ưu tốc độ** - Rate limiting thông minh

### ⚠️ Điểm Yếu

1. **Phụ thuộc vào Windows** (sử dụng netsh)
2. **Cần quyền Administrator** để chạy
3. **Tỷ lệ thành công phụ thuộc vào độ mạnh mật khẩu**
4. **Mật khẩu mạnh (>12 ký tự, phức tạp) rất khó bẻ**

---

## 🎯 PHÂN TÍCH CÁC PHƯƠNG PHÁP TẤN CÔNG

### 1. 📚 **Tấn Công Từ Điển (Dictionary Attack)** - [2]
**Tỷ lệ thành công:** ⭐⭐⭐ (30-40%)
**Thời gian:** 5-30 phút

### 2. 🧠 **Tấn Công Thông Minh (Smart Attack)** - [3] ⭐ **KHUYẾN NGHỊ**
**Tỷ lệ thành công:** ⭐⭐⭐⭐ (50-70%)
**Thời gian:** 10-60 phút

### 3. 💪 **Tấn Công Vũ Phu (Brute Force)** - [4]
**Tỷ lệ thành công:** ⭐⭐ (10-20%)
**Thời gian:** 5 phút - vài ngày

### 4. 🏠 **Tấn Công Router Mặc Định** - [5]
**Tỷ lệ thành công:** ⭐⭐⭐⭐⭐ (80-90%)
**Thời gian:** 10 giây - 5 phút

### 5. 🔢 **Tấn Công Dựa Trên MAC** - [6]
**Tỷ lệ thành công:** ⭐⭐⭐ (30-40%)
**Thời gian:** 5-20 phút

### 6. 📍 **Tấn Công WPS PIN** - [7]
**Tỷ lệ thành công:** ⭐⭐ (20-30%)
**Thời gian:** 10-30 phút

### 7. 🎨 **Tấn Công Mẫu Nâng Cao** - [8]
**Tỷ lệ thành công:** ⭐⭐⭐ (35-45%)
**Thời gian:** 10-40 phút

### 8. 🔥 **TẤN CÔNG HYBRID** - [9] ⭐⭐ **TỶ LỆ THÀNH CÔNG CAO**
**Tỷ lệ thành công:** ⭐⭐⭐⭐ (60-75%)
**Thời gian:** 30-120 phút

### 9. 👥 **Tấn Công Mật Khẩu Cộng Đồng** - [10] ⭐ **MỚI**
**Tỷ lệ thành công:** ⭐⭐⭐⭐⭐ (70-85%)
**Thời gian:** 10 giây - 30 phút

### 10. 📅 **Tấn Công Mật Khẩu Lịch Sử** - [11] ⭐ **MỚI**
**Tỷ lệ thành công:** ⭐⭐⭐ (35-45%)
**Thời gian:** 15-45 phút

### 11. 🚀 **TẤN CÔNG TỐI THƯỢNG** - [12] ⭐⭐ **TỶ LỆ THÀNH CÔNG TUYỆT ĐỐI**
**Tỷ lệ thành công:** ⭐⭐⭐⭐⭐ (75-90%)
**Thời gian:** 1-4 giờ

---

## 🏆 KHUYẾN NGHỊ SỬ DỤNG

### 🥇 **Cho Người Mới Bắt Đầu:**
1. **[10] Tấn Công Mật Khẩu Cộng Đồng**
2. **[3] Tấn Công Thông Minh**
3. **[9] Tấn Công Hybrid**

### 🥈 **Cho Người Có Kinh Nghiệm:**
1. **[12] Tấn Công Tối Thượng**
2. **[5] Router Default Passwords**
3. **[9] Hybrid Attack**

### 🥉 **Theo Tình Huống:**
| Tình Huống | Phương Pháp Khuyến Nghị |
|------------|-------------------------|
| WiFi công cộng | [10] Community Password |
| Router mới | [5] Router Default |
| Không biết router model | [3] Smart Attack |
| Muốn tỷ lệ thành công cao nhất | [12] Ultimate Attack |
| Mật khẩu ngắn | [4] Brute Force |
| WiFi hiện đại | [12] Ultimate Attack |

---

## ⚙️ CẤU HÌNH NÂNG CAO

### Stealth Mode (Chế Độ Ẩn Danh)
- **MAC Spoofing:** Tự động thay đổi MAC address
- **Rate Limiting:** Giới hạn 60 lần thử/phút
- **Randomize Timing:** Thời gian ngẫu nhiên

### Safe Mode (Chế Độ An Toàn)
- **Router Attacks:** Tắt tấn công router
- **Auto Disconnect:** Tự động ngắt kết nối
- **No Router Damage:** Đảm bảo không làm hư router

---

## 📊 BẢNG SO SÁNH PHƯƠNG PHÁP

| Phương Pháp | Tỷ Lệ Thành Công | Tốc Độ | Độ Khó |
|-------------|------------------|--------|--------|
| [2] Dictionary | ⭐⭐⭐ (30-40%) | ⭐⭐⭐⭐ | Dễ |
| [3] Smart Attack | ⭐⭐⭐⭐ (50-70%) | ⭐⭐⭐ | Dễ |
| [4] Brute Force | ⭐⭐ (10-20%) | ⭐ | Dễ |
| [5] Router Default | ⭐⭐⭐⭐⭐ (80-90%) | ⭐⭐⭐⭐⭐ | Dễ |
| [12] Ultimate | ⭐⭐⭐⭐⭐ (75-90%) | ⭐ | Dễ |

---

## 🎯 KẾT LUẬN & KHUYẾN NGHỊ CUỐI CÙNG

### 🏆 **Top 3 Phương Pháp Hiệu Quả Nhất:**
1. **🥇 [12] TẤN CÔNG TỐI THƯỢNG** (75-90% thành công)
2. **🥈 [10] TẤN CÔNG MẬT KHẨU CỘNG ĐỒNG** (70-85% thành công)
3. **🥉 [3] TẤN CÔNG THÔNG MINH** (50-70% thành công)

### 💡 **Chiến Lược Tối Ưu:**
```
1. Thử [10] Community Password Attack trước
   ↓ (Nếu thất bại)
2. Thử [3] Smart Attack
   ↓ (Nếu thất bại)
3. Thử [12] Ultimate Attack
```

---

## ⚠️ LƯU Ý QUAN TRỌNG

1. **Luôn chạy với quyền Administrator**
2. **Chỉ sử dụng trên mạng bạn sở hữu hoặc được phép**
3. **Mật khẩu mạnh (>12 ký tự, phức tạp) rất khó bẻ**
4. **Tool không đảm bảo 100% thành công**
5. **Tuân thủ pháp luật - không hack trái phép**

---

## 📜 THÔNG TIN BẢN QUYỀN

### Giấy Phép
**Copyright © 2025 QTUSDEV Team**

Tool này được phát hành dưới giấy phép:
- Chỉ sử dụng cho mục đích giáo dục và nghiên cứu bảo mật
- Không được sử dụng cho hoạt động bất hợp pháp
- Tác giả không chịu trách nhiệm cho việc sử dụng trái phép

### Điều Khoản Sử Dụng
1. Bạn phải có sự cho phép bằng văn bản để kiểm tra bất kỳ mạng nào
2. Không sử dụng tool để xâm nhập trái phép
3. Bạn chịu trách nhiệm cho mọi hành động sử dụng tool

---

## 📞 HỖ TRỢ & LIÊN HỆ

- **Website:** https://qtusdev.website
- **Tác giả:** QTUSDEV Team
- **Phiên bản:** 2.0
- **Cập nhật:** Tháng 1, 2025

---

**⚠️ CẢNH BÁO CUỐI CÙNG:**  
**Sử dụng tool này cho mục đích bất hợp pháp là vi phạm pháp luật và có thể dẫn đến truy tố hình sự. Chỉ sử dụng trên các mạng bạn sở hữu hoặc có sự cho phép bằng văn bản.**

**Chúc bạn sử dụng tool hiệu quả và có trách nhiệm! 🚀**
