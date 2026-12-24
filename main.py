from devices.camera import Camera
from devices.sensor import Sensor
from devices.alarm import Alarm

camera = Camera("Room Cam 1", "IDLE")
sensor = Sensor("Main Door Sen 1", "ACTIVE")
alarm = Alarm("Room Alarm", "IDLE")

print(camera.getState())
print(alarm.getState())
print(sensor.getState())

alarm.start()
print(alarm.getState())

alarm.stop()
print(alarm.getState())