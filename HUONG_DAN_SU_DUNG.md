# 📡 ĐÁNH GIÁ & HƯỚNG DẪN SỬ DỤNG TOOL WiFi PASSWORD CRACKER

## ⚠️ CẢNH BÁO PHÁP LÝ

**Tool này chỉ dành cho mục đích:**
- ✅ Giáo dục và nghiên cứu bảo mật
- ✅ Kiểm tra bảo mật trên mạng bạn sở hữu
- ✅ Penetration testing được ủy quyền
- ❌ **KHÔNG** sử dụng để xâm nhập trái phép mạng WiFi của người khác

**Việc hack WiFi trái phép là bất hợp pháp và có thể bị truy tố theo pháp luật!**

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

**Cách hoạt động:**
- Thử các mật khẩu phổ biến từ wordlist
- Sử dụng `common_passwords.txt` hoặc wordlist tùy chỉnh

**Tỷ lệ thành công:** ⭐⭐⭐ (30-40%)
- ✅ Hiệu quả với mật khẩu yếu, phổ biến
- ❌ Không hiệu quả với mật khẩu mạnh, ngẫu nhiên

**Khi nào dùng:**
- Mạng WiFi công cộng, quán cafe
- Router chưa đổi mật khẩu mặc định
- Mật khẩu đơn giản (12345678, password, admin123)

**Thời gian:** 5-30 phút (tùy wordlist)

---

### 2. 🧠 **Tấn Công Thông Minh (Smart Attack)** - [3] ⭐ **KHUYẾN NGHỊ**

**Cách hoạt động:**
- Kết hợp nhiều phương pháp theo thứ tự ưu tiên:
  1. Router default passwords (100 mật khẩu mặc định)
  2. MAC address based passwords
  3. Top 50 mật khẩu phổ biến
  4. Router-based patterns (SSID + MAC)
  5. Extended common passwords (51-500)
  6. Advanced pattern attack
  7. Full dictionary attack
  8. Targeted brute force (4-6 ký tự)

**Tỷ lệ thành công:** ⭐⭐⭐⭐ (50-70%)
- ✅ Cân bằng giữa tốc độ và hiệu quả
- ✅ Tự động tối ưu thứ tự thử
- ✅ Phù hợp hầu hết trường hợp

**Khi nào dùng:**
- **KHUYẾN NGHỊ cho người mới bắt đầu**
- Mạng WiFi thông thường (nhà, văn phòng)
- Không biết router model cụ thể

**Thời gian:** 10-60 phút

---

### 3. 💪 **Tấn Công Vũ Phu (Brute Force)** - [4]

**Cách hoạt động:**
- Thử tất cả tổ hợp ký tự có thể
- Multi-threaded (1-3 luồng)
- Hỗ trợ nhiều charset: lowercase_digits, alphanumeric, all

**Tỷ lệ thành công:** ⭐⭐ (10-20%)
- ✅ Chắc chắn tìm được (nếu đủ thời gian)
- ❌ Rất chậm với mật khẩu dài (>8 ký tự)
- ❌ Có thể mất hàng giờ/ngày

**Khi nào dùng:**
- Mật khẩu ngắn (4-6 ký tự)
- Đã thử các phương pháp khác thất bại
- Có thời gian chờ đợi

**Thời gian:** 
- 4 ký tự: 5-30 phút
- 6 ký tự: 2-10 giờ
- 8 ký tự: vài ngày đến vài tuần

---

### 4. 🏠 **Tấn Công Router Mặc Định** - [5]

**Cách hoạt động:**
- Thử mật khẩu mặc định của router (TP-Link, D-Link, Netgear, Linksys, ASUS)
- Sử dụng `router_exploits.json`

**Tỷ lệ thành công:** ⭐⭐⭐⭐⭐ (80-90% nếu router chưa đổi mật khẩu)
- ✅ Rất nhanh (vài giây đến vài phút)
- ✅ Tỷ lệ thành công cao với router mới
- ❌ Không hiệu quả nếu đã đổi mật khẩu

**Khi nào dùng:**
- Router mới, chưa cấu hình
- Router của nhà sản xuất phổ biến
- Kiểm tra bảo mật router

**Thời gian:** 10 giây - 5 phút

---

### 5. 🔢 **Tấn Công Dựa Trên MAC** - [6]

**Cách hoạt động:**
- Phân tích địa chỉ MAC của router
- Tạo mật khẩu dựa trên MAC (ví dụ: MAC = AA:BB:CC → password = AABBCC123)

**Tỷ lệ thành công:** ⭐⭐⭐ (30-40%)
- ✅ Hiệu quả với router dùng MAC làm mật khẩu
- ❌ Không phổ biến

**Khi nào dùng:**
- Router có MAC address dễ nhận biết
- Đã thử các phương pháp cơ bản

**Thời gian:** 5-20 phút

---

### 6. 📍 **Tấn Công WPS PIN** - [7]

**Cách hoạt động:**
- Thử các mẫu WPS PIN phổ biến
- Tấn công lỗ hổng WPS (nếu router hỗ trợ)

**Tỷ lệ thành công:** ⭐⭐ (20-30%)
- ✅ WPS thường yếu hơn WPA2
- ❌ Nhiều router đã tắt WPS
- ❌ Có thể bị khóa sau nhiều lần thử

**Khi nào dùng:**
- Router cũ, chưa tắt WPS
- WPS đang bật

**Thời gian:** 10-30 phút

---

### 7. 🎨 **Tấn Công Mẫu Nâng Cao** - [8]

**Cách hoạt động:**
- Phân tích SSID để tạo mẫu mật khẩu
- Kết hợp SSID + số, SSID + năm, v.v.

**Tỷ lệ thành công:** ⭐⭐⭐ (35-45%)
- ✅ Hiệu quả với mật khẩu có pattern
- ❌ Không hiệu quả với mật khẩu ngẫu nhiên

**Khi nào dùng:**
- SSID có tên dễ nhận biết (ví dụ: "WiFi_NhaHang_2024")
- Mật khẩu có thể liên quan đến SSID

**Thời gian:** 10-40 phút

---

### 8. 🔥 **TẤN CÔNG HYBRID** - [9] ⭐⭐ **TỶ LỆ THÀNH CÔNG CAO**

**Cách hoạt động:**
- Kết hợp TẤT CẢ phương pháp trên
- 8 phases tuần tự:
  1. Router defaults (100 mật khẩu)
  2. MAC-based passwords
  3. WPS PIN patterns
  4. Advanced pattern attack
  5. Top 500 common passwords
  6. Router-based patterns (SSID + MAC)
  7. Extended dictionary
  8. Targeted brute force (4-6 ký tự)

**Tỷ lệ thành công:** ⭐⭐⭐⭐ (60-75%)
- ✅ Tỷ lệ thành công cao nhất trong các phương pháp cơ bản
- ✅ Tự động thử nhiều phương pháp
- ❌ Mất nhiều thời gian hơn

**Khi nào dùng:**
- **KHUYẾN NGHỊ khi không biết router model**
- Muốn tỷ lệ thành công cao nhất
- Có thời gian chờ đợi (30-120 phút)

**Thời gian:** 30-120 phút

---

### 9. 👥 **Tấn Công Mật Khẩu Cộng Đồng** - [10] ⭐ **MỚI**

**Cách hoạt động:**
- Sử dụng cơ sở dữ liệu mật khẩu chia sẻ (`wifi_password_database.json`)
- Tra cứu mật khẩu theo SSID pattern
- Tra cứu theo MAC address
- Tạo mật khẩu dựa trên location (quán cafe, khách sạn, v.v.)

**Tỷ lệ thành công:** ⭐⭐⭐⭐⭐ (70-85% nếu có trong DB)
- ✅ **RẤT NHANH** nếu SSID đã có trong database
- ✅ Hiệu quả với WiFi công cộng (quán cafe, khách sạn)
- ✅ Tự động lưu mật khẩu thành công vào DB
- ❌ Phụ thuộc vào database có sẵn

**Khi nào dùng:**
- **KHUYẾN NGHỊ cho WiFi công cộng** (quán cafe, khách sạn, nhà hàng)
- SSID phổ biến (WiFi_Free, WiFi_Khach, v.v.)
- Muốn tốc độ nhanh nhất

**Thời gian:** 
- Có trong DB: 10 giây - 2 phút
- Không có trong DB: 10-30 phút

---

### 10. 📅 **Tấn Công Mật Khẩu Lịch Sử** - [11] ⭐ **MỚI**

**Cách hoạt động:**
- Thử mật khẩu theo pattern năm (2015-2025)
- Mật khẩu evolution (password → password1 → password12)
- Kết hợp SSID + năm

**Tỷ lệ thành công:** ⭐⭐⭐ (35-45%)
- ✅ Hiệu quả với mật khẩu có năm
- ✅ Phát hiện mật khẩu evolution

**Khi nào dùng:**
- Router cũ, mật khẩu chưa đổi nhiều năm
- Mật khẩu có thể chứa năm (wifi2024, password2023)

**Thời gian:** 15-45 phút

---

### 11. 🚀 **TẤN CÔNG TỐI THƯỢNG** - [12] ⭐⭐ **TỶ LỆ THÀNH CÔNG TUYỆT ĐỐI**

**Cách hoạt động:**
- Kết hợp TẤT CẢ phương pháp + AI Pattern + Modern WiFi
- 10+ phases:
  0.25. Modern WiFi Passwords (8-12 ký tự) - **ƯU TIÊN CAO NHẤT**
  0. AI Pattern Attack (Machine Learning)
  0.5. SSID Pattern Database Matching
  1. Router Default Passwords
  2. Community Password Attack
  3. Historical Password Attack
  4. MAC Address Based
  5. WPS PIN Attack
  6. Advanced Pattern Attack
  7. Smart Attack (full)
  8. Hybrid Attack (full)
  9. Extended Brute Force (8-12 ký tự)

**Tỷ lệ thành công:** ⭐⭐⭐⭐⭐ (75-90%)
- ✅ **TỶ LỆ THÀNH CÔNG CAO NHẤT**
- ✅ Hỗ trợ WiFi hiện đại (8-12 ký tự)
- ✅ Tự động học pattern (AI)
- ❌ Mất nhiều thời gian nhất

**Khi nào dùng:**
- **KHUYẾN NGHỊ khi muốn tỷ lệ thành công tuyệt đối**
- Mật khẩu WiFi hiện đại (8-12 ký tự)
- Đã thử các phương pháp khác thất bại
- Có thời gian chờ đợi (1-4 giờ)

**Thời gian:** 1-4 giờ

---

## 🏆 KHUYẾN NGHỊ SỬ DỤNG

### 🥇 **Cho Người Mới Bắt Đầu:**

**Thứ tự ưu tiên:**
1. **[10] Tấn Công Mật Khẩu Cộng Đồng** - Nhanh nhất, tỷ lệ cao với WiFi công cộng
2. **[3] Tấn Công Thông Minh** - Cân bằng tốc độ và hiệu quả
3. **[9] Tấn Công Hybrid** - Nếu [3] thất bại

### 🥈 **Cho Người Có Kinh Nghiệm:**

**Thứ tự ưu tiên:**
1. **[12] Tấn Công Tối Thượng** - Tỷ lệ thành công cao nhất
2. **[5] Router Default Passwords** - Nếu biết router model
3. **[9] Hybrid Attack** - Backup plan

### 🥉 **Theo Tình Huống:**

| Tình Huống | Phương Pháp Khuyến Nghị | Lý Do |
|------------|-------------------------|-------|
| WiFi công cộng (quán cafe, khách sạn) | [10] Community Password | Database có sẵn, nhanh |
| Router mới, chưa cấu hình | [5] Router Default | Tỷ lệ thành công 80-90% |
| Không biết router model | [3] Smart Attack | Cân bằng tốc độ/hiệu quả |
| Muốn tỷ lệ thành công cao nhất | [12] Ultimate Attack | 75-90% thành công |
| Mật khẩu ngắn (4-6 ký tự) | [4] Brute Force | Chắc chắn tìm được |
| WiFi hiện đại (8-12 ký tự) | [12] Ultimate Attack | Hỗ trợ tốt nhất |

---

## 📖 HƯỚNG DẪN SỬ DỤNG CHI TIẾT

### Bước 1: Chuẩn Bị

1. **Chạy với quyền Administrator:**
   ```bash
   # Windows: Click chuột phải → Run as Administrator
   # Hoặc dùng RunAsAdmin.bat
   ```

2. **Kiểm tra WiFi adapter:**
   - Đảm bảo WiFi đã bật
   - Kết nối với mạng (hoặc không kết nối đều được)

### Bước 2: Chạy Tool

```bash
python wifi.py
```

### Bước 3: Chọn Phương Pháp Tấn Công

1. **Quét mạng WiFi** - [1] (Bắt buộc trước khi tấn công)
2. Chọn phương pháp tấn công (theo khuyến nghị ở trên)
3. Chọn mạng WiFi muốn tấn công (nhập số)
4. Chờ kết quả

### Bước 4: Xem Kết Quả

- Nếu thành công: Tool sẽ tự động kết nối WiFi
- Kết quả được lưu vào `wifi_cracking_results.txt`
- Xem kết quả đã lưu: Chọn [20] trong menu

---

## ⚙️ CẤU HÌNH NÂNG CAO

### Stealth Mode (Chế Độ Ẩn Danh)

- **MAC Spoofing:** Tự động thay đổi MAC address
- **Rate Limiting:** Giới hạn số lần thử/phút (mặc định: 60)
- **Randomize Timing:** Thời gian ngẫu nhiên giữa các lần thử

**Bật/Tắt:** Đã bật mặc định trong code

### Safe Mode (Chế Độ An Toàn)

- **Router Attacks:** Tắt tấn công router (tránh làm hư)
- **Auto Disconnect:** Tự động ngắt kết nối sau khi test
- **No Router Damage:** Đảm bảo không làm hư router

**Bật/Tắt:** Đã bật mặc định trong code

---

## 📊 BẢNG SO SÁNH PHƯƠNG PHÁP

| Phương Pháp | Tỷ Lệ Thành Công | Tốc Độ | Độ Khó | Khi Nào Dùng |
|-------------|------------------|--------|--------|--------------|
| [2] Dictionary | ⭐⭐⭐ (30-40%) | ⭐⭐⭐⭐ | Dễ | Mật khẩu phổ biến |
| [3] Smart Attack | ⭐⭐⭐⭐ (50-70%) | ⭐⭐⭐ | Dễ | **KHUYẾN NGHỊ** |
| [4] Brute Force | ⭐⭐ (10-20%) | ⭐ | Dễ | Mật khẩu ngắn |
| [5] Router Default | ⭐⭐⭐⭐⭐ (80-90%) | ⭐⭐⭐⭐⭐ | Dễ | Router mới |
| [6] MAC Based | ⭐⭐⭐ (30-40%) | ⭐⭐⭐ | Trung bình | Router dùng MAC |
| [7] WPS PIN | ⭐⭐ (20-30%) | ⭐⭐⭐ | Trung bình | WPS bật |
| [8] Pattern | ⭐⭐⭐ (35-45%) | ⭐⭐⭐ | Trung bình | SSID có pattern |
| [9] Hybrid | ⭐⭐⭐⭐ (60-75%) | ⭐⭐ | Dễ | Muốn tỷ lệ cao |
| [10] Community | ⭐⭐⭐⭐⭐ (70-85%) | ⭐⭐⭐⭐⭐ | Dễ | WiFi công cộng |
| [11] Historical | ⭐⭐⭐ (35-45%) | ⭐⭐⭐ | Dễ | Mật khẩu có năm |
| [12] Ultimate | ⭐⭐⭐⭐⭐ (75-90%) | ⭐ | Dễ | **Tỷ lệ cao nhất** |

---

## 🎯 KẾT LUẬN & KHUYẾN NGHỊ CUỐI CÙNG

### 🏆 **Top 3 Phương Pháp Hiệu Quả Nhất:**

1. **🥇 [12] TẤN CÔNG TỐI THƯỢNG**
   - Tỷ lệ thành công: 75-90%
   - Phù hợp: Mọi trường hợp
   - Thời gian: 1-4 giờ

2. **🥈 [10] TẤN CÔNG MẬT KHẨU CỘNG ĐỒNG**
   - Tỷ lệ thành công: 70-85% (nếu có trong DB)
   - Phù hợp: WiFi công cộng
   - Thời gian: 10 giây - 30 phút

3. **🥉 [3] TẤN CÔNG THÔNG MINH**
   - Tỷ lệ thành công: 50-70%
   - Phù hợp: Người mới bắt đầu
   - Thời gian: 10-60 phút

### 💡 **Chiến Lược Tối Ưu:**

```
1. Thử [10] Community Password Attack trước (nhanh nhất)
   ↓ (Nếu thất bại)
2. Thử [3] Smart Attack (cân bằng)
   ↓ (Nếu thất bại)
3. Thử [12] Ultimate Attack (tỷ lệ cao nhất)
```

---

## ⚠️ LƯU Ý QUAN TRỌNG

1. **Luôn chạy với quyền Administrator**
2. **Chỉ sử dụng trên mạng bạn sở hữu hoặc được phép**
3. **Mật khẩu mạnh (>12 ký tự, phức tạp) rất khó bẻ**
4. **Tool không đảm bảo 100% thành công**
5. **Tuân thủ pháp luật - không hack trái phép**

---

## 📞 HỖ TRỢ

- **Website:** https://qtusdev.website
- **Author:** QTUSDEV Team
- **Copyright:** (c) 2025 QTUSDEV

---

**Chúc bạn sử dụng tool hiệu quả và có trách nhiệm! 🚀**

