class MeasurePoint:
    def __init__(self, distance, amplitude):
        self.distance = distance
        self.amplitude = amplitude

    def __str__(self):
        if (self.distance + self.amplitude) == 0:
           return "-"
        else:
          return "{:.2f}m , {:.2f}mV".format(self.distance, self.amplitude)

class Measurments:
  def __init__(self):
    self.channel_0 = []
    self.channel_1 = []
    self.channel_2 = []
    self.channel_3 = []

class MeasurmentsVCT:
  def __init__(self, length_0, length_1, length_2, length_3):
    self.length_0 = length_0
    self.length_1 = length_1
    self.length_2 = length_2
    self.length_3 = length_3
    self.faults = []
