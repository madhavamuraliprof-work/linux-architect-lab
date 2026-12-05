import shutil

total, used, free = shutil.disk_usage("/")
percent_used = (used / total) * 100

print(f"Total Disk: {total // (2**30)} GB")
print(f"Used Disk:  {used // (2**30)} GB ({percent_used:.1f}%)")
print(f"Free Disk:  {free // (2**30)} GB")

