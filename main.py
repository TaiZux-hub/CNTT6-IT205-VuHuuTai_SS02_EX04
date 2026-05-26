age = int(input("Enter patient age: "))
systolic_bp = int(input("Enter systolic blood pressure: "))
blood_sugar = int(input("Enter blood sugar level: "))

if age < 0 or systolic_bp < 0 or blood_sugar < 0:

    print("ERROR:")
    print("Dữ liệu nhập vào không hợp lệ")

else:
    if age >= 75:
        print("SURGERY REJECTED. Reason: Age exceeds safe surgery limit.")
    else:
        if systolic_bp < 90 or systolic_bp > 140:
            print("SURGERY REJECTED. Reason: Unsafe systolic blood pressure.")
        else:
            if blood_sugar >= 150:
                print("SURGERY REJECTED. Reason: Blood sugar level too high.")
            else:
                print("SURGERY APPROVED. Patient is eligible for surgery.")

print("Screening process completed.")