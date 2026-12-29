print("==========================================")
print("             SOUTHWING🪽         ")
print("------------------------------------------")
print("    ✈️ FOR ENGINEERING OFFICERS🌐")
print("    🎫REGISTER YOUR ASSIGNED CITY")
print("==========================================")

class WeatherApp:
    def __init__(self, app_name, location):
        self.app_name = app_name
        self.location = location
        self.weather_reports = []
        print(f"{app_name} for {location} is online.")

    def add_report(self, report):
        if report == "":
            print("Weather report cannot be empty.")
        else:
            self.weather_reports.append(report)
            print(f"'{report}' added.")

    def remove_report(self, report):
        if report in self.weather_reports:
            self.weather_reports.remove(report)
            print(f"'{report}' removed.")
        else:
            print(f"'{report}' is not in the weather system.")

    def show(self):
        print(
            f"{self.app_name}, weather reports: "
            f"{len(self.weather_reports)}",
            self.weather_reports
        )

    
    def __del__(self):
        print(f"Closing {self.app_name}. Goodbye!")


weather = WeatherApp(
    "Air Force Weather Monitoring System",
    "Air Operations Region"
)

while True:
    choice = input(
        "\n1. Add Weather Report"
        "\n2. Remove Weather Report"
        "\n3. Show Weather Reports"
        "\n4. Close App"
        "\nChoice: "
    ).strip()

    if choice == "1":
        weather.add_report(input("Enter weather report: ").strip())
    elif choice == "2":
        weather.remove_report(
            input("Enter report to remove: ").strip()
        )
    elif choice == "3":
        weather.show()
    elif choice == "4":
        del weather
        break
    else:
        print("Please type 1, 2, 3 or 4.")

print("------------------------------------------")
print(" © 2026 SOUTHWING🪽 |📡 OFFICIAL Department of Aeorospace")
print("==========================================")        
