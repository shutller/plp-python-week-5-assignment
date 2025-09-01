#parent class
class Device:
    def __init__(self, name, model, device_type):
        self.name = name
        self.device_type = device_type
        self.model = model

    def device_info(self):
        return f"Device Name: {self.name}, Model: {self.model}, Type: {self.device_type}"

#child class
class Television(Device):   
    def __init__(self, name, model, screen_size):
        super().__init__(name, model, "Television")
        self.screen_size = screen_size

    def device_info(self):
        base_info = super().device_info()
        return f"{base_info}, Screen Size: {self.screen_size} inches"


# Create a Television object
tv = Television("Living Room TV", "Samsung", 55)
print(tv.device_info())
        
        
        
        