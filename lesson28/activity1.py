class vehicle:
    def __init__(self,name,max_speed,mileage):
        self.name=name
        self.max_speed=max_speed
        self.mileage=mileage
class bus(vehicle):
    pass
school_bus=bus("school volvo ",100,18)
print("name of the bus ",school_bus.name)
print("max speed of the bus ",school_bus.max_speed)
print("mileage of the vehicle ",school_bus.mileage)
