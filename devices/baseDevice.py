from abc import ABC, abstractmethod

class Device(ABC):

  def __init__(self, name:str, state:str = "IDLE"):
    self.name = name
    self.state = state

  @abstractmethod
  def start(self):
    pass

  @abstractmethod
  def stop(self):
    pass
  
  def getName(self):
    return self.name

  def getState(self):
    return self.state

  def setState(self, state):
    self.state = state