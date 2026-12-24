from devices.camera import Camera
from devices.sensor import Sensor
from devices.alarm import Alarm

class Controller():

  def __init__(self, camera: Camera, sensor: Sensor, alarm: Alarm):
    self.camera = camera
    self.sensor = sensor
    self.alarm = alarm