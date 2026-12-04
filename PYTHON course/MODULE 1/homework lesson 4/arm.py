print("==========================================")
print("             SOUTHWING🪽         ")
print("==========================================")
print("       💻 SOFTWARE ENGINEERING "
               "TECHNOLOGY DEPARTMENT")
print("------------------------------------------")
print(" AVIATION CODES ASSISTANCE CAN BE TAKEN")


number = input("📥 Enter a number: ")


digit_count = len(number)
print("🔍 Number of digits:",digit_count)

total = 0


for digit in number:
    power = int(digit) ** digit_count
    print(" ⚙️ "  , digit, "to the power", digit_count, "=", power)
    total += power

print("🧮 Sum of the powers =", total)

if total == int(number):
    print("✅ " , number, "is an Armstrong number!")
else:
    print("❌ " , number, "is not an Armstrong number.")   

print("------------------------------------------")
print(" © 2026 SOUTHWING🪽 | OFFICIAL DATA CENTER🏢")
print("==========================================")
