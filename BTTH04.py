LINE = "-" * 67
student_name = input("Vui lòng nhập tên: ")

student_age = int(input("Vui lòng nhập tuổi của bạn: "))

average_score = float(input("Vui lòng nhập điểm trung bình của bạn: "))

bonus_score = average_score + 0.5
print(LINE)

print("--- THÔNG TIN HỌC SINH ---")

print(
    f"Tên học sinh: {student_name} \n"
    f"Tuổi: {student_age} \n"
    f"Điểm trung bình: {average_score} \n"
    f"Điểm sau khi thưởng: {bonus_score} \n"
)

print(LINE)


print("\n\n\n\n\n")

print(LINE)
print("--- THÔNG TIN LOG ---")
print(
    f"  [student_name]  - Kiểu dữ liệu: {type(student_name).__name__} \n "
    f"  [student_age]   - Kiểu dữ liệu: {type(student_age).__name__} \n "
    f"  [average_score] - Kiểu dữ liệu: {type(average_score).__name__} \n "
    f"  [bonus_score]   - Kiểu dữ liệu: {type(bonus_score).__name__} \n "
)
print(LINE)