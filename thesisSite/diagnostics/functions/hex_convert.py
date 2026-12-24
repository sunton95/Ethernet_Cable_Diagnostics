import matplotlib.pyplot as plt
from io import StringIO
import numpy as np

from .measurement import MeasurePoint
from .communication_PHY import *

def hex_amplitude_distance(hexData): # Rename this function
    """
    Seperates the hexadecimal data into Distance, Amplitude, and polarity
    Data recived from ethernet PHY
    Used on registers 16 - 19 Page 5
    """

    # Suitable mask to extract bits
    mask_polarity   = 0x8000 
    mask_amplitude  = 0x7F00 
    mask_distance   = 0x00FF

    # Constants
    mVOLT_SCALE = 7.8125
    DISTANCE_SCALE = 0.8193
    DISTANCE_CONST = -1.5966

    polarity    = bin((hexData & mask_polarity) >> 15)
    amplitude   = bin((hexData & mask_amplitude) >> 8)
    distance    = bin(hexData & mask_distance)
    
    if (int(amplitude, 2)) == 0:
        return MeasurePoint(0, 0) 
    else:
        # Check if the polarity is positive or negative
        polarity = int(polarity, 2)
        if polarity< 1 :polarity = -1

        amplitude = polarity * int(amplitude, 2) * mVOLT_SCALE # Calcs Amplitude
        distance = DISTANCE_SCALE*int(distance, 2) + DISTANCE_CONST # Calcs distance from datasheet graph

        data = MeasurePoint(distance, amplitude)

        return data    

def hex_to_settings_VCTcontrol(registerValue):
    """
    Converts Page 5 register 23 bits to individual settings
    """
    channel_select_mask     = 0x3800
    sample_average_mask     = 0x0700
    hysteresis_detect_mask  = 0x003F
    mode_mask               = 0x00C0

    number = registerValue

    channel_select      = bin((number & channel_select_mask) >> 11)
    sample_average      = bin((number & sample_average_mask) >> 8)
    mode                = bin((number & mode_mask) >> 6)
    hysteresis_detect   = bin(number & hysteresis_detect_mask)
    

    return VCTControl(int(channel_select, 2), int(sample_average, 2), int(hysteresis_detect, 2), int(mode, 2))

def hex_to_settings_threshold_pos(register):
    """
    Thresholds Registers to individual settings
    Page 5 Register 25,26,27,28
    Page 7 Register 25,26,27,28  
    """
    upperMask = 0x7F00
    lowerMask = 0x007F

    crossPair   = register.registers['5_25']
    samePair_1  = register.registers['5_26']
    samePair_2  = register.registers['5_27']
    samePair_3  = register.registers['5_28']

    return ThresholdsPositive(
        int(bin(crossPair & lowerMask), 2),
        int(bin((crossPair & upperMask) >> 8), 2),

        int(bin(samePair_1 & lowerMask), 2),
        int(bin((samePair_1 & upperMask) >> 8), 2),

        int(bin(samePair_2 & lowerMask), 2),
        int(bin((samePair_2 & upperMask) >> 8), 2),

        int(bin((samePair_3 & lowerMask)), 2)
    )

def hex_to_settings_threshold_neg(register):
    """
    Thresholds Registers to individual settings
    Page 5 Register 25,26,27,28
    Page 7 Register 25,26,27,28  
    """
    upperMask = 0x7F00
    lowerMask = 0x007F

    crossPair   = register.registers['7_25']
    samePair_1  = register.registers['7_26']
    samePair_2  = register.registers['7_27']
    samePair_3  = register.registers['7_28']

    return ThresholdsNegative(
        int(bin(crossPair & lowerMask), 2),
        int(bin((crossPair & upperMask) >> 8), 2),

        int(bin(samePair_1 & lowerMask), 2),
        int(bin((samePair_1 & upperMask) >> 8), 2),

        int(bin(samePair_2 & lowerMask), 2),
        int(bin((samePair_2 & upperMask) >> 8), 2),

        int(bin((samePair_3 & lowerMask)), 2)
    )

def hex_to_settings_VCTPulse(registerValue):
    """
    Converts Page 5 register 28 bits to individual settings
    """
    peak_mask = 0x2000
    break_mask = 0x1000
    width_mask = 0x0C00
    amplitude_mask = 0x0300
    measurementPoint_mask = 0x0080
    samePair_mask = 0x007F

    number = registerValue

    return VCTTransmitPulseControl(
        int(bin((number & peak_mask) >> 13), 2),
        int(bin((number & break_mask) >> 12), 2),
        int(bin((number & width_mask) >> 10), 2),
        int(bin((number & amplitude_mask) >> 8), 2),
        int(bin((number & measurementPoint_mask) >> 7), 2),
        int(bin(number & samePair_mask), 2),
    )

def hex_skew_polarity(skew, polarity):
    skew_0_mask = 0x000F
    skew_1_mask = 0x00F0
    skew_2_mask = 0x0F00
    skew_3_mask = 0xF000
    pol_0_mask = 0x0
    pol_1_mask = 0x1
    pol_2_mask = 0x2
    pol_3_mask = 0x3
    AB_mask = 0x4
    CD_mask = 0x5
    valid_mask = 0x6

    return SkewPolarity(
        int(bin((skew & skew_0_mask)), 2),
        int(bin((skew & skew_1_mask) >> 4), 2),
        int(bin((skew & skew_2_mask) >> 8), 2),
        int(bin((skew & skew_3_mask) >> 12), 2),
        int(bin((polarity & valid_mask) >> 6), 2),
        int(bin((polarity & CD_mask) >> 5), 2),
        int(bin((polarity & AB_mask) >> 4), 2),
        int(bin((polarity & pol_0_mask)), 2),
        int(bin((polarity & pol_1_mask) >> 1), 2),
        int(bin((polarity & pol_2_mask) >> 2), 2),
        int(bin((polarity & pol_3_mask) >> 3), 2)  
    )




