class Device:
    """Base class for electronic devices."""
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        self._powered_on = False  # protected/private-by-convention

    def power_on(self):
        self._powered_on = True
        return f"{self.brand} {self.model} powered on."

    def power_off(self):
        self._powered_on = False
        return f"{self.brand} {self.model} powered off."

    def describe(self):
        return f"{self.brand} {self.model}"

class Smartphone(Device):
    """Smartphone extends Device with phone-specific attributes and methods."""
    def __init__(self, brand, model, storage_gb, camera_mp, battery_percent=100):
        super().__init__(brand, model)
        self.storage_gb = storage_gb
        self.camera_mp = camera_mp
        self._battery_percent = battery_percent  # encapsulated attribute

    # property to safely access battery
    @property
    def battery(self):
        return self._battery_percent

    @battery.setter
    def battery(self, value):
        if not (0 <= value <= 100):
            raise ValueError("Battery percent must be between 0 and 100.")
        self._battery_percent = value

    def take_photo(self):
        if not self._powered_on:
            return "Turn the phone on first."
        return f"Photo taken with {self.camera_mp}MP camera."

    def install_app(self, app_name, size_mb):
        if size_mb > self.storage_gb * 1024:
            return "Not enough storage."
        return f"Installed {app_name} ({size_mb}MB)."

    # override describe to include smartphone details
    def describe(self):
        base = super().describe()
        return f"{base} — {self.storage_gb}GB, {self.camera_mp}MP camera, {self._battery_percent}% battery"

# Example usage
if __name__ == "__main__":
    phone = Smartphone("Nokia", "X100", storage_gb=128, camera_mp=48, battery_percent=85)
    print(phone.describe())                 # unique values from constructor
    print(phone.power_on())
    print(phone.take_photo())
    phone.battery = 90                       # uses setter validation
    print(f"Battery now: {phone.battery}%")

