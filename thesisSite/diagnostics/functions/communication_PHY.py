from pyrpio.mdio import MDIO
import time
from .measurement import Measurments, MeasurmentsVCT

class CableDiagnostics:
  """
  Class for initiating the cable diagnostics of the Marvell PHY and functions for accessing the PHY registers

  Access to internal PHYs is via internal SMI address 0x1 - 0x4 using Clause 22 access.
  Internal PHYs are accessed via internal address
  0x01 for Port 1, 0x02 for Port 2... 0x04 for Port 4.
  Currently hard coded for port 1
  """
  PORT_ONE, PORT_TWO, PORT_THREE, PORT_FOUR = 0x11, 0x12, 0x13, 0x14 # Selects 

  PHYADDR = 0x1c
  SMI_PHY_COMMAND = 0x18
  SMI_PHY_DATA = 0x19

  PAGE_ADDRESS = 0x16 # Register 22 bits 7 to 0 are used to specify the page

  # Page 0 registers
  COPPER_CONTROL_1 = 16
  RECEIVE_ERROR_COUNTER = 21

  # Page 5 registers, Advanced VCT, set register 22 to 5
  CHANNEL_ZERO, CHANNEL_ONE, CHANNEL_TWO, CHANNEL_THREE = 16, 17, 18, 19
  VCT_CONTROL = 0x17
  PAIR_SKEW = 20
  POLARITY = 21
  VCT_SAMPLE_POINT = 24
  VCT_CROSSPAIR = 25
  VCT_SAMEPAIR_0_1 = 26
  VCT_SAMEPAIR_2_3 = 27
  VCT_SAMEPAIR_PULSE_CONTROL = 28

  # Page 6 registers, Packet Gen/Chk, set register 22 to 6
  PACKET_GENERATOR = 16
  CRC_COUNTER = 17
  CHECKER_CONTROL = 18

  # Page 7 registers, Cable Diagnostics, set register 22 to 7
  PAIR_ZERO_LENGTH = 16
  PAIR_ONE_LENGTH = 17
  PAIR_TWO_LENGTH = 18
  PAIR_THREE_LENGTH = 19
  DIAGNOSTICS_RESULTS = 20
  DIAGNOSTICS_CONTROL = 21
  VCT_CROSSPAIR_NEGATIVE = 25
  VCT_SAMEPAIR_NEGATIVE_0_1 = 26
  VCT_SAMEPAIR_NEGATIVE_2_3 = 27
  VCT_SAMEPAIR_NEGATIVE_PULSE_CONTROL = 28

  # Commands for VCT control 
  #TRANSMITTER_CHANNEL_SELECT = 14 # Unsure about this register

  def __init__(self):
    """
    Initiats the cable diagnostics communication with the PHY
    """
    # Sets GPIO pins for MDIO communication
    self.mdio_bus = MDIO(clk_pin=16, data_pin=20, path='/dev/gpiochip0')
    self.registers = {}
    
    # Remove this eventually
    self.registers = {
      "5_23": "0",
      "5_25": "0",
      "5_26": "0",
      "5_27": "0",
      "5_28": "0",
      "6_16": "0",
      "6_17": "0",
      "7_21": "0",
      "7_25": "0",
      "7_26": "0",
      "7_27": "0",
      "7_28": "0",
    }
    # Function for creating a test of sample point

        # Funtcion using the diagnostics results

  def SMI_access_read(self, port, register):
    """
    Checks that the SMI PHY Unit is not busy and returns the registers value
    return: the registers value
    """
    START = 0x9
    READ = 0x2

    smiMode = int(bin(START << 12), 2)
    op = int(bin(READ << 10), 2)
    po = int(bin(port << 5), 2)
    reg = int(bin(register), 2)

    packet = int(bin(smiMode | op | po | reg), 2)

    # TODO This needs to be checked before every acccess to the register
    #while (hex(self.mdio_bus.read_c22_register(self.PHYADDR, 0x18)) & 0x8000):
      #time.sleep(0.01)

    self.mdio_bus.write_c22_register(self.PHYADDR, self.SMI_PHY_COMMAND, packet)
    val = self.mdio_bus.read_c22_register(self.PHYADDR, self.SMI_PHY_DATA)

    return val
    
  def SMI_access_write(self, port, register, val):
    """
    Checks that the SMI PHY Unit is not busy and returns the registers value
    return: the registers value
    """
    START = 0x9
    WRITE = 0x1

    smiMode = int(bin(START << 12), 2)
    op = int(bin(WRITE << 10), 2)
    po = int(bin(port << 5), 2)
    reg = int(bin(register), 2)

    packet = int(bin(smiMode | op | po | reg), 2)

    #while (hex(self.mdio_bus.read_c22_register(self.PHYADDR, 0x18)) & 0x8000):
      #time.sleep(0.01)

    self.mdio_bus.write_c22_register(self.PHYADDR, self.SMI_PHY_DATA, val)
    self.mdio_bus.write_c22_register(self.PHYADDR, self.SMI_PHY_COMMAND, packet) 

  def read_PHY(self):
    """
    Reads and stores the register containing PHY settings
    """
    self.mdio_bus.open()

    # Set the PHY page to 5
    self.SMI_access_write(self.PORT_ONE, self.PAGE_ADDRESS , 0x05)
    
    self.registers["5_23"] = self.SMI_access_read(self.PORT_ONE, self.VCT_CONTROL)
    self.registers["5_25"] = self.SMI_access_read(self.PORT_ONE, self.VCT_CROSSPAIR)
    self.registers["5_26"] = self.SMI_access_read(self.PORT_ONE, self.VCT_SAMEPAIR_0_1)
    self.registers["5_27"] = self.SMI_access_read(self.PORT_ONE, self.VCT_SAMEPAIR_2_3)
    self.registers["5_28"] = self.SMI_access_read(self.PORT_ONE, self.VCT_SAMEPAIR_PULSE_CONTROL)

    # Set the PHY page to 6
    self.SMI_access_write(self.PORT_ONE, self.PAGE_ADDRESS , 0x06)
    self.registers["6_16"] = self.SMI_access_read(self.PORT_ONE, self.PACKET_GENERATOR)
    self.registers["6_17"] = self.SMI_access_read(self.PORT_ONE, self.CRC_COUNTER)


    # Set the PHY page to 7
    self.SMI_access_write(self.PORT_ONE, self.PAGE_ADDRESS , 0x07)
    self.registers["7_21"] = self.SMI_access_read(self.PORT_ONE, self.DIAGNOSTICS_CONTROL)
    self.registers["7_25"] = self.SMI_access_read(self.PORT_ONE, self.VCT_CROSSPAIR_NEGATIVE)
    self.registers["7_26"] = self.SMI_access_read(self.PORT_ONE, self.VCT_SAMEPAIR_NEGATIVE_0_1)
    self.registers["7_27"] = self.SMI_access_read(self.PORT_ONE, self.VCT_SAMEPAIR_NEGATIVE_2_3)
    self.registers["7_28"] = self.SMI_access_read(self.PORT_ONE, self.VCT_SAMEPAIR_NEGATIVE_PULSE_CONTROL)

    self.mdio_bus.close()

  def set_PHY(self, packet_5_23, thresholds_pos, packet_5_28, packet_7_21, thresholds_neg):
    
    # The following code takes the settings from the form
    # and transform it to byte packets, this is sent to the PHY
    cha = int(bin(packet_5_23.channel_select << 11), 2)
    sam = int(bin(packet_5_23.sample_average << 8), 2)
    mod = int(bin(packet_5_23.mode << 6), 2)
    hys = int(bin(packet_5_23.hysteresis_detect), 2)
    bits_5_23 = int(bin(cha | sam | mod | hys), 2)

    up = int(bin(thresholds_pos.cross_over_30m << 8), 2)
    low = int(bin(thresholds_pos.cross_under_30m), 2)
    bits_5_25 = int(bin(up | low), 2)

    up = int(bin(thresholds_pos.same_10m_50m << 8), 2)
    low = int(bin(thresholds_pos.same_under_10m), 2)
    bits_5_26 = int(bin(up | low), 2)

    up = int(bin(thresholds_pos.same_110m_140m << 8), 2)
    low = int(bin(thresholds_pos.same_50m_110m), 2)
    bits_5_27 = int(bin(up | low), 2)

    pea = int(bin(packet_5_28.peakSelect << 13), 2)
    bre = int(bin(packet_5_28.breakLinkSelect << 12), 2)
    wid = int(bin(packet_5_28.pulseWidth << 10), 2)
    amp = int(bin(packet_5_28.pulseAmplitude << 8), 2)
    mes = int(bin(packet_5_28.measurementPoint << 7), 2)
    thr = int(bin(packet_5_28.same_over_140m), 2)
    bits_5_28 = int(bin(pea | bre | wid | amp | mes | thr), 2)

    up = int(bin(thresholds_neg.cross_over_30m << 8), 2)
    low = int(bin(thresholds_neg.cross_under_30m), 2)
    bits_7_25 = int(bin(up | low), 2)

    up = int(bin(thresholds_neg.same_10m_50m << 8), 2)
    low = int(bin(thresholds_neg.same_under_10m), 2)
    bits_7_26 = int(bin(up | low), 2)

    up = int(bin(thresholds_neg.same_110m_140m << 8), 2)
    low = int(bin(thresholds_neg.same_50m_110m), 2)
    bits_7_27 = int(bin(up | low), 2)

    bits_7_28 = int(bin(thresholds_neg.same_over_140m), 2)

    self.mdio_bus.open()

    self.SMI_access_write(self.PORT_ONE, self.PAGE_ADDRESS , 0x05) # Go to page 5 in PHY
    self.SMI_access_write(self.PORT_ONE, self.VCT_CONTROL , bits_5_23)
    self.SMI_access_write(self.PORT_ONE, self.VCT_CROSSPAIR , bits_5_25)
    self.SMI_access_write(self.PORT_ONE, self.VCT_SAMEPAIR_0_1 , bits_5_26)
    self.SMI_access_write(self.PORT_ONE, self.VCT_SAMEPAIR_2_3 , bits_5_27)
    self.SMI_access_write(self.PORT_ONE, self.VCT_SAMEPAIR_PULSE_CONTROL , bits_5_28)

    self.SMI_access_write(self.PORT_ONE, self.PAGE_ADDRESS , 0x07) # Go to page 7 in PHY
    self.SMI_access_write(self.PORT_ONE, self.VCT_CROSSPAIR_NEGATIVE , bits_7_25)
    self.SMI_access_write(self.PORT_ONE, self.VCT_SAMEPAIR_NEGATIVE_0_1 , bits_7_26)
    self.SMI_access_write(self.PORT_ONE, self.VCT_SAMEPAIR_NEGATIVE_2_3 , bits_7_27)
    self.SMI_access_write(self.PORT_ONE, self.VCT_SAMEPAIR_NEGATIVE_PULSE_CONTROL , bits_7_28)

    self.mdio_bus.close()

  def test_progress(self):
    """
    Checks if the test is in progress
    param:  mask specifies where the progress bit is  
    return: 0 if the test is completed, 
            1 when the test is in progress
    """
    MASK = 0x4000

    reg = self.SMI_access_read(self.PORT_ONE, self.VCT_CONTROL)
    val = int(bin((reg & MASK) >> 14), 2)

    if val:
      return 0
    
    return 1

  def run_test(self):
    from .bit_operation import insert_bits

    results = Measurments()

    channel_select = [0, 4, 5, 6, 7]

    START_TEST = 0x8000

    self.mdio_bus.open()

    TEST_PARAMS = 0x0603 # Sets the test to 128samples, 23.44mv Hysteresis, Maximum Peak

    self.SMI_access_write(self.PORT_ONE, self.PAGE_ADDRESS , 0x05) # Go to page 5 in PHY
    self.SMI_access_write(self.PORT_ONE, self.VCT_CONTROL , TEST_PARAMS)

    for x in range(0, 5):
      startTest = int(bin(START_TEST | self.SMI_access_read(self.PORT_ONE, self.VCT_CONTROL)), 2)

      # Changes the channel select for each test
      startTest = insert_bits(startTest, channel_select[x], 11, 3)
      print(bin(startTest))

      self.SMI_access_write(self.PORT_ONE, self.VCT_CONTROL , startTest)

      while(self.test_progress()): # waiting for test to complete
        time.sleep(0.1)

      cha_0 = self.SMI_access_read(self.PORT_ONE, self.CHANNEL_ZERO)
      cha_1 = self.SMI_access_read(self.PORT_ONE, self.CHANNEL_ONE)
      cha_2 = self.SMI_access_read(self.PORT_ONE, self.CHANNEL_TWO)
      cha_3 = self.SMI_access_read(self.PORT_ONE, self.CHANNEL_THREE)

      results.channel_0.append(cha_0)
      results.channel_1.append(cha_1)
      results.channel_2.append(cha_2)
      results.channel_3.append(cha_3)

    self.mdio_bus.close()

    return results

  def run_VCT(self):

    START_TEST = 0x8000

    self.mdio_bus.open()
    self.SMI_access_write(self.PORT_ONE, self.PAGE_ADDRESS , 0x07) # Go to page 7 in PHY
    startTest = int(bin(START_TEST  | self.SMI_access_read(self.PORT_ONE, self.DIAGNOSTICS_CONTROL)), 2)
    self.SMI_access_write(self.PORT_ONE, self.DIAGNOSTICS_CONTROL , startTest)

    time.sleep(10)

    # Page 7, Register 16, 17, 18, 19 Length to fault
    length_0 = self.SMI_access_read(self.PORT_ONE, self.PAIR_ZERO_LENGTH)   / 100
    length_1 = self.SMI_access_read(self.PORT_ONE, self.PAIR_ONE_LENGTH)    / 100
    length_2 = self.SMI_access_read(self.PORT_ONE, self.PAIR_TWO_LENGTH)    / 100
    length_3 = self.SMI_access_read(self.PORT_ONE, self.PAIR_THREE_LENGTH)  / 100

    result = MeasurmentsVCT("{}m".format(length_0), "{}m".format(length_1), "{}m".format(length_2), "{}m".format(length_3))

    # Page 7, Register 20 Diagnostics Results
    fault = self.SMI_access_read(self.PORT_ONE, 20)

    MASK0 = 0x000F
    MASK1 = 0x00F0
    MASK2 = 0x0F00
    MASK3 = 0xF000

    fault_code = []
    fault_code.append(bin(fault & MASK0))
    fault_code.append(bin((fault & MASK1) >> 4))
    fault_code.append(bin((fault & MASK2) >> 8))
    fault_code.append(bin((fault & MASK3) >> 12))

    for cha in fault_code:
      if int(cha, 2) == 1:
        result.faults.append("Pair OK")
      elif int(cha, 2) == 2:
        result.faults.append("Pair Open")
      elif int(cha, 2) == 3:
        result.faults.append("Same Pair Short")
      elif int(cha, 2) == 4:
        result.faults.append("Cross Pair Short")
      elif int(cha, 2) == 9:
        result.faults.append("Pair Busy")
      else:
        result.faults.append("Invalid Value")

    self.mdio_bus.close()

    return result

  def disable_link_pulse(self):

    #Disable link pulses and enables downshifts 0x8800
    LINK = 0x0800
    RESET = 0x8000

    self.mdio_bus.open()

    self.SMI_access_write(self.PORT_ONE, self.PAGE_ADDRESS , 0x00) # Go to page 0 in PHY
    disableLink = int(bin(LINK | self.SMI_access_read(self.PORT_ONE, self.COPPER_CONTROL_1)), 2)
    self.SMI_access_write(self.PORT_ONE, self.COPPER_CONTROL_1, disableLink)

    reset = int(bin(RESET | self.SMI_access_read(self.PORT_ONE, 0)), 2)
    self.SMI_access_write(self.PORT_ONE, 0, reset) # software reset of the port

    time.sleep(1)

    #self.SMI_access_write(self.PORT_ONE, self.COPPER_CONTROL_1, disableLink)

    self.mdio_bus.close()

  def skew_polarity(self):

    self.mdio_bus.open()
    self.SMI_access_write(self.PORT_ONE, self.PAGE_ADDRESS , 0x05) # Go to page 5 in PHY

    # Page 5, Register 20, 21
    skew = self.SMI_access_read(self.PORT_ONE, self.PAIR_SKEW)
    polarity = self.SMI_access_read(self.PORT_ONE, self.POLARITY)

    self.mdio_bus.close()

    return skew, polarity
  
  def enable_packet_gen(self, test_length):
    #0xFC48 FE4A
    PACKET_TEST = 0x004A
    COUNT_MASK = 0xFF00
    ERROR_MASK = 0x00FF
    CLEAR_COUNT = 0x0010
    PACKET_RES = 0x0010
    END_TEST = 0x1000

    start_time = time.time()

    tot_p = 0
    tot_e = 0

    self.mdio_bus.open()

    self.SMI_access_write(self.PORT_TWO, self.PAGE_ADDRESS , 0x06) # Go to page 6 in PHY port 1
    self.SMI_access_write(self.PORT_ONE, self.PAGE_ADDRESS , 0x06) # Go to page 6 in PHY port 1
    self.SMI_access_write(self.PORT_ONE,  self.PACKET_GENERATOR, PACKET_RES)
    self.SMI_access_write(self.PORT_TWO,  self.PACKET_GENERATOR, PACKET_TEST)

    time.sleep(20)

    self.SMI_access_write(self.PORT_ONE, self.PAGE_ADDRESS , 0x00) # Go to page 0 in PHY port 1
    link_speed = self.SMI_access_read(self.PORT_ONE, 17) # Read the link speed
    link = bin((link_speed & 0xC000) >> 14)
    link = int(link, 2)

    if link == 0:
      link = 10
    elif link == 1:
      link = 100
    elif link == 2:
      link  = 1000
    else:
      link = 0

    print()
    print("-----------------------TEST START-----------------------")
    print()
    print("Test will run for: {}h, 1518 Byte, Continuously ".format(test_length))
    print("Link speed: {} Mbps".format(link))
    print()
    print("-----------------------TEST START-----------------------")
    print()

    duration = 0
    self.SMI_access_write(self.PORT_ONE, self.PAGE_ADDRESS , 0x06) # Go to page 6 in PHY port 1
    self.SMI_access_write(self.PORT_ONE, self.CHECKER_CONTROL, CLEAR_COUNT) # Clear the count

    while(duration < test_length): # Duration in hours 0.01666 for min
      
      #self.SMI_access_write(self.PORT_ONE, self.CHECKER_CONTROL, CLEAR_COUNT) # Clear the count
      time.sleep(10)
      #err = self.SMI_access_read(self.PORT_ONE, self.CRC_COUNTER)
      #packet = bin((err & COUNT_MASK) >> 8)
      #error = bin((err & ERROR_MASK))
      #tot_p += int(packet, 2)
      #tot_e += int(error, 2)

      duration = (time.time()  - start_time) / (60*60)

      elapsed_procent = (duration/test_length) * 100

      print("Testing: {:.2f}% of {} h".format(elapsed_procent, test_length), end="\r")

      #print("Elapsed Time: {:.2f}h".format(duration))

      #print("CRC Errors: {}, (10s interval): {} Elapsed time: {:.2f}".format(tot_e, int(error, 2), duration))
      #print("Received: {}, Error: {}, TOT: Rec: {}, Error: {}, Elapsed time: {:.2f}".format(int(packet, 2), int(error, 2), tot_p, tot_e, duration))

    self.SMI_access_write(self.PORT_TWO,  self.PACKET_GENERATOR, END_TEST)

    print("-----------------------TEST COMPLETE--------------------")
    time.sleep(10)

    self.SMI_access_write(self.PORT_ONE, self.PAGE_ADDRESS , 0x0) # Go to page 0 in PHY port 1
    res_err = self.SMI_access_read(self.PORT_ONE, self.RECEIVE_ERROR_COUNTER)

    print("Total errors since last read: {}".format(res_err))

    self.SMI_access_write(self.PORT_ONE, self.PAGE_ADDRESS , 0x06)
    err = self.SMI_access_read(self.PORT_ONE, self.CRC_COUNTER)
    error = bin((err & ERROR_MASK))

    print("CRC error register count: {}".format(int(error, 2)))

    print("-----------------------TEST COMPLETE--------------------")

    self.mdio_bus.close()

  def test(self):
    ERROR_MASK = 0x00FF

    self.mdio_bus.open()

    self.SMI_access_write(self.PORT_ONE, self.PAGE_ADDRESS , 0x0) # Go to page 0 in PHY port 1
    res_err = self.SMI_access_read(self.PORT_ONE, self.RECEIVE_ERROR_COUNTER)

    print("Total errors since last read: {}".format(res_err))

    self.SMI_access_write(self.PORT_ONE, self.PAGE_ADDRESS , 0x06)
    err = self.SMI_access_read(self.PORT_ONE, self.CRC_COUNTER)
    error = bin((err & ERROR_MASK))

    print("CRC error register count: {}".format(int(error, 2)))

    self.mdio_bus.close()

"""
The follwing classes stores PHY settings from registers:

Page 5, Register 23, Register 25, Register 26, Register 27, Register 28
Page 6, Register 16, Register 17
Page 7, Register 21, Register 25, Register 26, Register 27, Register 28
"""
class VCTControl():
  def __init__(self, channel_select, sample_average, hysteresis_detect, mode):
    self.channel_select     = channel_select
    self.sample_average     = sample_average
    self.hysteresis_detect  = hysteresis_detect
    self.mode               = mode

class ThresholdsPositive():
  def __init__(self, cross_under_30m, cross_over_30m, same_under_10m, same_10m_50m, same_50m_110m, same_110m_140m, same_over_140m):
    self.cross_under_30m  = cross_under_30m
    self.cross_over_30m   = cross_over_30m
    self.same_under_10m   = same_under_10m
    self.same_10m_50m     = same_10m_50m
    self.same_50m_110m    = same_50m_110m
    self.same_110m_140m   = same_110m_140m
    self.same_over_140m   = same_over_140m

class ThresholdsNegative():
  def __init__(self, cross_under_30m, cross_over_30m, same_under_10m, same_10m_50m, same_50m_110m, same_110m_140m, same_over_140m):
    self.cross_under_30m  = cross_under_30m
    self.cross_over_30m   = cross_over_30m
    self.same_under_10m   = same_under_10m
    self.same_10m_50m     = same_10m_50m
    self.same_50m_110m    = same_50m_110m
    self.same_110m_140m   = same_110m_140m
    self.same_over_140m  = same_over_140m

class VCTTransmitPulseControl():
  def __init__(self, peakSelect, breakLinkSelect, pulseWidth, pulseAmplitude, measurementPoint, same_over_140m):
    self.peakSelect       = peakSelect
    self.breakLinkSelect  = breakLinkSelect
    self.pulseWidth       = pulseWidth
    self.pulseAmplitude   = pulseAmplitude
    self.measurementPoint = measurementPoint
    self.same_over_140m  = same_over_140m

class CopperPacketGeneration():
  def __init__(self, packetBurst, SelfClear, enable_CRC_checker, enable_packet_generator, payload, packetLength, errorPacket):
    self.packetBurst = packetBurst
    self.SelfClear = SelfClear
    self.enable_CRC_checker = enable_CRC_checker
    self.enable_packet_generator = enable_packet_generator
    self.payload = payload
    self.packetLength = packetLength
    self.errorPacket = errorPacket

class CheckerControl():
  def __init__(self, crcReset, enableStub):
    self.crcReset = crcReset
    self.enableStub = enableStub

class CableDiagnosticsControl():
  def __init__(self, lengthUnits):
    self.lengthUnits = lengthUnits

class SkewPolarity():
  def __init__(self, skew_0, skew_1, skew_2, skew_3, valid, CD_crossover, AB_crossover, pol_0, pol_1, pol_2, pol_3):
   self.skew_0 = skew_0
   self.skew_1 = skew_1 
   self.skew_2 = skew_2
   self.skew_3 = skew_3
   self.valid = valid
   self.CD_crossover = CD_crossover
   self.AB_crossover = AB_crossover
   self.pol_0 = pol_0
   self.pol_1 = pol_1
   self.pol_2 = pol_2 
   self.pol_3 = pol_3

   