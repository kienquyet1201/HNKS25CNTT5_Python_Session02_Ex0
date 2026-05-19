from datetime import datetime
print(datetime.now())

name_patient = input('Mời nhập tên bệnh nhân: ').strip();
birth_year = int(input('Mời bạn nhập năm sinh: '));
sick_number = int(input('Mời bạn nhập số ngày bị bệnh: '));
temp = float(input('Mời bạn nhập nhiệt độ cơ thể (°C): '));
cost = int(input('Mời bạn nhập viện phí: '))

if name_patient == "":
    print("Tên không được để trống");
elif birth_year <= 1900 and birth_year >= 2026:
    print("Năm sinh phải nằm trong khoảng hợp lệ (1900 → năm hiện tại)");
elif sick_number <= 0:
    print("Số ngày bị bệnh không hợp lệ");
elif temp > 30 and temp < 45:
    print("Nhiệt độ không hợp lệ");
elif cost < 0:
    print("Chi phí khám không hợp lệ");

year_old = 2026 - birth_year;
surcharge = cost * 0.1;
total_surcharge = cost + int(surcharge);

if temp > 38 and sick_number >= 3:
    print("Tình trạng: Nguy Hiểm");
    if year_old > 60:
        print("Mức độ ưu tiên: Cấp Cứu");
    else:
        print("Mức độ ưu tiên: Ưu tiên cao");
elif temp > 38 and sick_number < 3:
    print("Tình trạng: Sốt cao");
    print("Mức độ ưu tiên: Bình thường");
elif temp > 37.5:
    print("Tình trạng: Sốt nhẹ");
    print("Mức độ ưu tiên: Bình thường");
else:
    print("Tình trạng: Bình thường");
    print("Mức độ ưu tiên: Bình thường");   