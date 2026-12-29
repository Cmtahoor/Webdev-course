print("=========================================")
print("              SOUTHWING🪽 ")
print("------------------------------------------")
print("     ⚙️|ENGINEERING DEPARTMENT|🛠️")
print("-----------------------------------------")

class Aircraft:
    def __init__(self, name, speed):
        self.name = name
        self.__speed = 0
        self.set_speed(speed)

    def get_speed(self):
        return self.__speed

    def set_speed(self, value):
        # Speed must be a whole number from 0 to 3000
        ok = type(value) == int and 0 <= value <= 3000

        if ok:
            self.__speed = value
        else:
            print(f"{self.name}: speed must be a whole number from 0 to 3000, not {value!r}.")

    def show_info(self):
        print(f"{self.name}: speed {self.get_speed()} km/h")

    def flight_action(self):
        print(f"{self.name} is ready for flight.")


class Ghostwing(Aircraft):
    def flight_action(self):
        print(f"👻 {self.name} is flying at stealth speed! 🌫️")


class Nightfury(Aircraft):
    def flight_action(self):
        print(f"🐉 {self.name} is flying at dragon speed! 🔥")


class Stormbreaker(Aircraft):
    def flight_action(self):
        print(f"⚡ {self.name} is flying at storm speed! 🌩️")


# Aircraft speed team
aircraft = [
    Ghostwing("Ghostwing", 1200),
    Nightfury("Nightfury", 1800),
    Stormbreaker("Stormbreaker", 2500)
]


# Start speed dashboard
print("✈️ === AIRCRAFT SPEED DASHBOARD === ⚡")

for plane in aircraft:
    plane.show_info()
    plane.flight_action()

# Speed updates
aircraft[0].set_speed(1400)
aircraft[1].set_speed("super fast")

print("🔥 Ghostwing updated speed:",
      aircraft[0].get_speed(), "km/h")

print("-----------------------------------------")
print("       PRECISION • SECURITY • LOGISTICS")
print("       ✈️ ENGINEERING EXCELLENCE")
print("------------------------------------------")
print("    © 2026 SOUTHWING🪽 | OFFICIAL Engineering department")
print("==========================================")
