error_count = 0
info_count = 0

with open("sample.log", "r") as file:
    for line in file:
        if "ERROR" in line:
            error_count += 1
        elif "INFO" in line:
            info_count += 1

print("Total INFO:", info_count)
print("Total ERROR:", error_count)

