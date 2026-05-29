employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

print(f"Mã nhân viên là: {employee['employee_id']}")
print(f"Họ tên nhân viên: {employee['full_name']}")
employee["status"] = "official"
employee["salary"] = 1500000
del employee["department"]
print("employee", employee)
