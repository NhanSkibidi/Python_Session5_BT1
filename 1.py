branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

# Nhập dữ liệu
revenues = [[0] * month_count for q in range(branch_count)]

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenues[branch-1][month-1] = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        print(f"Chi nhánh {branch}, tháng {month}: {revenues[branch-1][month-1]} triệu đồng")
