seconds = int(input("Input the seconds: "))


hour = seconds // 3600
minutes = (seconds % 3600) // 60
seconds_remaining = seconds % 60

print(f"{seconds} წამი არის:\nსაათი: {hour}\nწუთი: {minutes}\nწამი: {seconds_remaining}")

# 20000 წამი არის  5 საათი, 33 წუთი, 20 წამი