print("=========================================")
print("              SOUTHWING🪽 ")
print("------------------------------------------")
print("  🩺 |MEDICAL|&|EMERGENCY🚨 DEPARTMENT| ")
print("------------------------------------------")
print("   YOUR HEALTH IS OUR ENGINNEERING ASSET!")
print("=========================================")


print("OFFICER-HEALTH CHECKEUP")
name = input("👤 Enter your name: ")
rank = input("🎖️ Enter your rank: ")
department = input("🏢Department(Aerospace/Logistics/Air-Staff/Avionics): ")

working_hours = float(input("🪑Daily Working Hours?: "))
screen_time = float(input("💻 Programming Time (hours)?: "))
breaks = int(input("How Many Breaks are Taken while assembling?: "))
meals = input("🥗 How Is The Daily Meal Routine? (healthy/average/poor): ")

stress = int(input(" Enter Stress Level (1-10): "))
energy = int(input("🔋Enter Energy Level (1-10): "))

print("🎖️ Officer Rank:", rank)
print("🏢 Department:", department)

print("=========================================")

# PART 2 
if  working_hours > 8 :
    print("⚠️ WORKLOAD ALERT: Excessive working hours detected. Consider taking adequate rest.")
    
# PART 3 
if screen_time <= 8 :
    print("🌟 SCREEN TIME STATUS: Your screen time is within the set limit.")
else:
    print("⚠️ SCREEN ALERT: Reduce prolonged screen exposure and take regular eye breaks.")

if breaks < 3:
    print("⚠️ BREAK ALERT: Take regular breaks during working hours.")
else:
    print("🌟 BREAK STATUS: Good workplace break routine!")    

# PART 4 
if meals == "healthy":
    advice = "🥗 EXCELLENT! Maintain your balanced nutritional routine."
elif meals == "average":
    advice = "🍎 GOOD! Try including more fruits and vegetables."
else:
    advice = "⚠️ Improve your eating habits with balanced and nutritious meals."

# PART 5 
if stress <= 3:
    print("🌟 STRESS STATUS: Your reported stress level is low.")
elif stress <= 6:
    print("🧘 MODERATE STRESS: Consider relaxation and regular breaks.")
else:
    print("🚨 HIGH STRESS ALERT: Prioritize your wellbeing and seek support if needed.")

if energy <= 3:
    print("⚠️ ENERGY ALERT: Your energy level is low. Consider resting.")
elif energy <= 6:
    print("🔋 ENERGY STATUS: Moderate energy level.")
else:
    print("🌟 ENERGY STATUS: Excellent energy level!")

# PART 6 
print("\n========================================")
print("        SOUTHWING🪽  | GUIDANCE")
print("========================================")
print("🪑 Maintain a balanced working schedule.")
print("💻 Take regular breaks from screen exposure.")
print("🧍 Avoid sitting continuously for long periods.")
print("🥗 Follow a balanced and nutritious diet.")
print("🧘 Practice stress management techniques.")
print("🔋 Maintain your energy through healthy habits.")
print("😴 No extra working required")

# PART 7 
import datetime

today = datetime.datetime.now()

# FINAL OUTPUT
print("\n========================================")
print("     SOUTHWING🪽  |OFFICER HEALTH REPORT")
print("========================================")
print("👤 Officer Name:", name)
print("🪑 Working Hours:", working_hours)
print("💻 Screen Time:", screen_time)
print("🧍 Daily Breaks:", breaks)
print("🥗 Meal Routine:", meals)
print("😫 Stress Level:", stress, "/10")
print("🔋 Energy Level:", energy, "/10")
print("📅 Assessment Date:", today)
print("========================================")
print(" PROTECTING THOSE WHO ENGINEER THE FUTURE!")


print("==========================================")
print("               SOUTHWING🪽 ")
print("------------------------------------------")
print("⚕️ HEALTH • SAFETY • PERFORMANCE • EXCELLENCE")
print("------------------------------------------")
print(" 🛡️ PROTECTING THOSE WHO ENGINEER THE FUTURE!")
print("------------------------------------------")
print(" SOUTHWING 🪽 |⚙️ YOUR WELLNESS,THE ENGINE OF PROGRESS!")
print("     © 2026 SOUTHWING 🪽 | OFFICIAL RECORD")
print("==========================================")