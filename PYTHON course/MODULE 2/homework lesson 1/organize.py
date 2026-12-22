print("==========================================")
print("             SOUTHWING🪽         ")
print("------------------------------------------")
print("    🛰️ | AEROSPACE| & |FLEET DIVISION|")
print("       ADVANCED AIR OPERATIONS")
print("------------------------------------------")
print("       🛡️  RESTRICTED ACCESS")
print("==========================================")


planes = ["NightFury SW-190", "Bolt X-580", "Nightshade X-75", "Ghostwing-999","Boeing 737"]

planes.append("Shadowstrike SR-98")

if "Boeing 737" in planes:
    planes.remove("Boeing 737")

planes.sort()

print("Planes:", len(planes), planes)
print("First:", planes[0], "| Last:", planes[-1])


garages = ["S1", "W2", "W1", "S2","SW-1","SW-2"]


garage_of = dict(zip(planes, garages))

print("Garage map:", garage_of)


def where_is(plane):
    """Return the garage code or a message if the aircraft is not found."""

    return garage_of.get(plane, "Out of stock")



for name in ["Starbreaker X-25","Shadowstar SW-98"]:
    print(name, "->", where_is(name))



manager = {"Rank": "Officer-in-command", "Department": "Engineering"}


manager["Department"] = "Command & Control Office"
manager["planes_today"] = len(planes)

print("Details:", manager)

print("==========================================")
print("Southwing Command remains available for any further assistance")
print(        "coordination, or logistical support.")
print("------------------------------------------")
print("   🛠️  PRECISION • 🔒 SECURITY • ⚔️  AIR SUPPORT")
print("       ✈️  ENGINEERING EXCELLENCE")
print("------------------------------------------")
print("    © 2026 SOUTHWING🪽 |📡 OFFICIAL Airfleet")
print("==========================================")