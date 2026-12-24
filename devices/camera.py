from .baseDevice import Device

class Camera(Device):

  def start(self):
    print("Camera is starting")
    self.setState("ACTIVE")

  def stop(self):
    print("Camera is stopping")
    self.setState("IDLE")