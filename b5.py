# # 1. Thiết kế kiến trúc & luồng dữ liệu
# Bảng thiết kế dữ liệu
# Biến          |	Câu hỏi input	        |Kiểu dữ liệu
# patient_name	|Nhập họ và tên bệnh nhân:	 |   str
# patient_age	|Nhập tuổi (VD: 25):	     |  int
# spo2_level	|Nhập SpO2 (%), VD: 98:	     | int
# heart_rate	|Nhập nhịp tim (bpm), VD: 80:|	int
# has_insurance	|Có BHYT không? (yes/no):	 |  bool
#  
# 2.Luồng chương trình Pseudocode
# Nhập 5 thông tin

# Chuẩn hoá:
# - name strip
# - yes/no → True/False

# Phân luồng y khoa:
# - nếu spo2 < 90 OR heart_rate > 120 → ĐỎ
# - elif spo2 90–95 OR heart_rate 100–120 → VÀNG
# - else → XANH

# Tính viện phí:
# - age < 6 OR age >= 80 → 0
# - elif có BHYT → 50%
# - else → 100%

# In:
# - Phiếu khám
# - Log type()

# 3. Code Python
print("=== KIOSK PHÂN LUỒNG BỆNH NHÂN ===")

# 1. INPUT
patient_name = input("Nhập họ tên bệnh nhân: ").strip()
patient_age = int(input("Nhập tuổi: "))
spo2_level = int(input("Nhập SpO2 (%): "))
heart_rate = int(input("Nhập nhịp tim (bpm): "))
has_insurance = input("Có BHYT không (yes/no): ").strip().lower() == "yes"

# 2. PHÂN LUỒNG
if spo2_level < 90 or heart_rate > 120:
    level = "ĐỎ"
elif 90 <= spo2_level <= 95 or 100 <= heart_rate <= 120:
    level = "VÀNG"
else:
    level = "XANH"

# 3. VIỆN PHÍ
if patient_age < 6 or patient_age >= 80:
    fee_rate = 0
elif has_insurance:
    fee_rate = 0.5
else:
    fee_rate = 1

# 4. OUTPUT
print("\n--- PHIẾU KHÁM ---")
print("Tên:", patient_name)
print("Tuổi:", patient_age)
print("SpO2:", spo2_level)
print("Nhịp tim:", heart_rate)
print("Mức ưu tiên:", level)
print("Tỷ lệ viện phí:", int(fee_rate * 100), "%")

# 5. LOG TYPE
print("\n--- TYPE CHECK ---")
print(type(patient_name))
print(type(patient_age))
print(type(spo2_level))
print(type(heart_rate))
print(type(has_insurance))
print(type(level))
print(type(fee_rate))