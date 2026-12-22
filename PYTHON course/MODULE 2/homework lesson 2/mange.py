print("==========================================")
print("             SOUTHWING🪽         ")
print("------------------------------------------")
print(" 🛰️ |AEROSPACE| & |AIRFLEET DIVISION|")
print("       ADVANCED AIR OPERATIONS")
print("------------------------------------------")
print("       🛡️  RESTRICTED ACCESS")
print("==========================================")

Aircraft_controller = ("🎖️  Tahoor",1219, "Grade:A")

# TODO 1: print name and grade + section using slicing
print("🏅 Officer:", Aircraft_controller[0])
print("⚔️  Grade & 🪪   ID:", Aircraft_controller[1:])

# B: subjects as typed from the timetable
Garage1_list = ["Ghostwing-999", "NightFury SW-190", "Nightshade X-75", "Starbreaker X-25", "AirWolf X-17","nil","-"]
Garage2_list = ["Ghostwing-999", "Shadowstrike SR-98", "Nightshade X-75", "Shadowstar SW-24", "Shadowstrike SR-63",]

# TODO 2: create sets
jet1 = set(Garage1_list)
jet2 = set(Garage2_list)

print("✈️  Garage1-list:", len(Garage1_list), sorted(Garage1_list))

# TODO 3: update the sets
jet1.discard("nil")
jet2.add("DarkPhantom SW-34")
jet1.discard("-")

print("Launching:", sorted(jet1))
print("Designing:", sorted(jet2))

# TODO 4: four set operations
print("🎯 Southwing-Designs:", sorted(jet1 & jet2))
print("🚀 Aerospace-requirement:", sorted(jet1 | jet2))
print("🚩 Avionics-support:", sorted(jet1 - jet2))
print("🚁 Launching-nextmonth:", sorted(jet1 ^ jet2))

print("==========================================")
print("Southwing Command remains available for any further assistance")
print(        "coordination, or logistical support.")
print("------------------------------------------")
print("  🛠️  PRECISION • 🔒 SECURITY • ⚔️  AIR SUPPORT")
print("        ✈️  ENGINEERING EXCELLENCE")
print("------------------------------------------")
print("    © 2026 SOUTHWING🪽 |📡 OFFICIAL Airfleet")
print("==========================================")