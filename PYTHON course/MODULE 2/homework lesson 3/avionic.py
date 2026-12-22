print("==========================================")
print("             SOUTHWING🪽         ")
print("------------------------------------------")
print("       ADVANCED AIR OPERATIONS")
print("------------------------------------------")
class Autopilot:
    manufacturer = "SOUTHWING 🪽"

    def __init__(self, name, model, battery):
        self.name = name
        self.model = model
        self.battery = min(battery, 100)

    def introduce(self):
        print(f"✈️  Welcome aboard! I am {self.name}, "
              f"your {self.model} autopilot.")
        print("🔥 Buckle up. The skies are cloudy today!")
        print(f"🔋 Battery status: {self.battery}%")

    def charge(self, amount):
        if amount <= 0:
            return "Charge amount must be positive."

        self.battery = min(self.battery + amount, 100)

        return f"{self.name} charged to {self.battery}%"


# Create aircraft robots
Air1 = Autopilot("NightFury", "T-100", 40)
Air2 = Autopilot("Ghostwing", "J-200", 120)

# Introductions
Air1.introduce()
Air2.introduce()

# Charging
print(Air1.charge(50))
print(Air1.charge(30))
print(Air1.charge(-5))

print("------------------------------------------")
print("    © 2026 SOUTHWING🪽 |📡AIR DEFENSE OPERATIONS")
print("==========================================")