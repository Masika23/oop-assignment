# Base class
class Device:
    def _init_(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"

# Derived class (inheritance from Device)
class Smartphone(Device):
    def _init_(self, brand, model, storage, battery):
        super()._init_(brand, model)  # call parent constructor
        self.storage = storage
        self.battery = battery
    
    def make_call(self, number):
        return f"Calling {number} using {self.device_info()}..."
    
    def charge(self):
        return f"{self.device_info()} is charging..."
    
    def phone_info(self):
        return f"{self.device_info()} with {self.storage}GB storage and {self.battery}mAh battery."
