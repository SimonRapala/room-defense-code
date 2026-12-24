from .baseDevice import Device

class Sensor(Device):

  def start(self):
    print("Sensor is starting")
    self.setState("ACTIVE")

  def stop(self):
    print("Sensor is stopping")
    self.setState("IDLE")