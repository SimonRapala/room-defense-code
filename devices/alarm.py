from .baseDevice import Device

class Alarm(Device):

  def start(self):
    print("Alarm is starting")
    self.setState("ACTIVE")

  def stop(self):
    print("Alarm is stopping")
    self.setState("IDLE")