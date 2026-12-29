print("=========================================")
print("              SOUTHWING🪽 ")
print("------------------------------------------")
print("    ⚙️ |ENGINEERING DEPARTMENT|🛠️")
print("-----------------------------------------")

from abc import ABC, abstractmethod
import inspect

class AircraftEngine(ABC):
    def __init__(self, name, engine_type):
        self.name = name
        self.engine_type = engine_type

    def display_info(self):
        print(f"{self.name} ({self.engine_type})")

    @abstractmethod
    def test_sound(self):
        pass


class JetEngine(AircraftEngine):
    def __init__(self, name, engine_type, power):
        super().__init__(name, engine_type)
        self.power = power

    def test_sound(self):
        print("⚠️  Requires maintenance check! 🔧")


class PropellerEngine(AircraftEngine):
    def __init__(self, name, engine_type, blades):
        AircraftEngine.__init__(self, name, engine_type)
        self.blades = blades

    def test_sound(self):
        print("⚠️  Requires maintenance check! 🛠️")



engines = [
    JetEngine("🔥  Ghostwing", "Turbofan", "High"),
    PropellerEngine("🐉  Nightfury", "Propeller", 4),
    JetEngine("🌩️  Stormbreaker", "Turbojet", "Extreme")
]


print("✈️  === AEROPLANE ENGINE VOICE TESTING === 🤖")

for engine in engines:
    engine.display_info()
    engine.test_sound()

print("Is AircraftEngine abstract?", inspect.isabstract(AircraftEngine))

print("-----------------------------------------")
print("  PRECISION • SECURITY • LOGISTICS")
print("    ✈️ ENGINEERING EXCELLENCE")
print("------------------------------------------")
print(" © 2026 SOUTHWING🪽 | OFFICIAL Engineering department")
print("==========================================")
