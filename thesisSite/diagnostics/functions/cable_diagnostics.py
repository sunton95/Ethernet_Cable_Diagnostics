from .measurement import *
from .hex_convert import *
from .communication_PHY import *

def threshold_graph(form):
    """
    Creates a graph based on the threshold currently set

    :param form: HTML Form, settings page contaning settings
    :return: Type svg
    """

    x = [10, 30, 80, 115, 140]
    positive = []
    negative = []

    fig = plt.figure()
    fig.set_size_inches(7,2)

    positive.append(float(form['same_positive_10m'].value()))
    positive.append(float(form['same_positive_10m_50m'].value()))
    positive.append(float(form['same_positive_50m_110m'].value()))
    positive.append(float(form['same_positive_110m_140m'].value()))
    positive.append(float(form['same_positive_140m'].value()))
    negative.append(float(form['same_negative_10m'].value()))
    negative.append(float(form['same_negative_10m_50m'].value()))
    negative.append(float(form['same_negative_50m_110m'].value()))
    negative.append(float(form['same_negative_110m_140m'].value()))
    negative.append(float(form['same_negative_140m'].value()))

    positive = [x * 7.8125 for x in positive]
    negative = [x * -7.8125 for x in negative]

    plt.plot(x, positive)
    plt.plot(x, negative)

    # Setting the fontsize of the axis label
    plt.xlabel('Length (m)', fontsize=11)
    plt.ylabel('Voltage (mV)', fontsize=11)
    plt.title('Thresholds')

    imgdata = StringIO()
    fig.savefig(imgdata, format='svg')
    imgdata.seek(0)

    data = imgdata.getvalue()
    return data

def save_settings(form):
    """
    Function for setting the settings of the PHY
    Each register of the PHY diagnostics is set

    :param form: HTML Form contaning settings
    """
    diagnostics = CableDiagnostics()

    packet_5_23 = VCTControl(
        int(form.cleaned_data['channel_select']),
        int(form.cleaned_data['averaged_samples']),
        int(form.cleaned_data['mode_select']),
        int(form.cleaned_data['detection_hysteresis'])
    )

    # Page 5 Register 25, 26, 27 thresholds
    thresholds_pos = ThresholdsPositive(
        int(form.cleaned_data['cross_positive_under_30']),
        int(form.cleaned_data['cross_positive_over_30']),
        int(form.cleaned_data['same_positive_10m']),
        int(form.cleaned_data['same_positive_10m_50m']),
        int(form.cleaned_data['same_positive_50m_110m']),
        int(form.cleaned_data['same_positive_110m_140m']),
        0
    )

    # Page 5 Register 28 Impedance Positive Threshold 4 and Transmit Pulse Control
    packet_5_28 = VCTTransmitPulseControl(
        int(form.cleaned_data['peak_select']),
        int(form.cleaned_data['break_select']),
        int(form.cleaned_data['pulse_width']),
        int(form.cleaned_data['pulse_amplitude']),
        int(form.cleaned_data['measure_point']),
        int(form.cleaned_data['same_positive_140m'])
    )
    
    # Page 6, Register 16
    #  Not yet implemented

    # Page 7, Register 21
    packet_7_21 = CableDiagnosticsControl(
        int(form.cleaned_data['length_units'])
    )

    # Page 7, Register 25, 26, 27, 28
    thresholds_neg = ThresholdsNegative(
        int(form.cleaned_data['cross_negative_over_30']),
        int(form.cleaned_data['cross_negative_under_30']),
        int(form.cleaned_data['same_negative_10m']),
        int(form.cleaned_data['same_negative_10m_50m']),
        int(form.cleaned_data['same_negative_50m_110m']),
        int(form.cleaned_data['same_negative_110m_140m']),
        int(form.cleaned_data['same_negative_140m'])
    )

    diagnostics.set_PHY(packet_5_23, thresholds_pos, packet_5_28, packet_7_21, thresholds_neg)
    
# Reads the settings from PHYs registers
def initial_settings(form):
    """
    Reads the intial setting of the PHY and sets the form to those settings

    :param form: HTML Form contaning settings
    """

    diagnostics = CableDiagnostics() # Read Registers

    diagnostics.read_PHY()

    vctControl = hex_to_settings_VCTcontrol(diagnostics.registers['5_23'])
    vctPulse = hex_to_settings_VCTPulse(diagnostics.registers['5_28'])

    threshold_pos = hex_to_settings_threshold_pos(diagnostics)
    threshold_neg = hex_to_settings_threshold_neg(diagnostics)

    # page 5:23 Settings
    form.fields['channel_select'].initial = str(vctControl.channel_select)
    form.fields['averaged_samples'].initial = str(vctControl.sample_average)
    form.fields['mode_select'].initial = str(vctControl.mode)
    form.fields['detection_hysteresis'].initial = str(vctControl.hysteresis_detect)

    # page 5:28 settings
    form.fields['peak_select'].initial = vctPulse.peakSelect
    form.fields['break_select'].initial = vctPulse.breakLinkSelect
    form.fields['measure_point'].initial = vctPulse.measurementPoint
    form.fields['pulse_width'].initial = str(vctPulse.pulseWidth)
    form.fields['pulse_amplitude'].initial = str(vctPulse.pulseAmplitude)

    #All thresholds from various pages and registers
    form.fields['cross_positive_over_30'].initial = str(threshold_pos.cross_over_30m)
    form.fields['cross_positive_under_30'].initial = str(threshold_pos.cross_under_30m) 
    form.fields['same_positive_10m'].initial = str(threshold_pos.same_under_10m)
    form.fields['same_positive_10m_50m'].initial = str(threshold_pos.same_10m_50m)
    form.fields['same_positive_50m_110m'].initial = str(threshold_pos.same_50m_110m)
    form.fields['same_positive_110m_140m'].initial = str(threshold_pos.same_110m_140m)
    form.fields['same_positive_140m'].initial = str(threshold_pos.same_over_140m)
    form.fields['cross_negative_over_30'].initial = str(threshold_neg.cross_over_30m)
    form.fields['cross_negative_under_30'].initial = str(threshold_neg.cross_under_30m) 
    form.fields['same_negative_10m'].initial = str(threshold_neg.same_under_10m)
    form.fields['same_negative_10m_50m'].initial = str(threshold_neg.same_10m_50m)
    form.fields['same_negative_50m_110m'].initial = str(threshold_neg.same_50m_110m)
    form.fields['same_negative_110m_140m'].initial = str(threshold_neg.same_110m_140m)
    form.fields['same_negative_140m'].initial = str(threshold_neg.same_over_140m)
 
def diagnostic_test():
    """
    Runs a diagnostics test and returns the result form the test
    """
    diagnostics = CableDiagnostics() # Read Registers

    result = diagnostics.run_test()

    for x in range(len(result.channel_0)):
        result.channel_0[x] = hex_amplitude_distance(result.channel_0[x])
        result.channel_1[x] = hex_amplitude_distance(result.channel_1[x])
        result.channel_2[x] = hex_amplitude_distance(result.channel_2[x])
        result.channel_3[x] = hex_amplitude_distance(result.channel_3[x])

    return result

def disable_link_pulse():
    diagnostics = CableDiagnostics()

    diagnostics.disable_link_pulse()

def VCT():
    diagnostics = CableDiagnostics()
    return diagnostics.run_VCT()

def skew_test():
    diagnostics = CableDiagnostics()
    skew, polarity = diagnostics.skew_polarity()
    skew_polarity = hex_skew_polarity(skew, polarity)

    skew_polarity.skew_0 = "{}ns".format(skew_polarity.skew_0 * 8)
    skew_polarity.skew_1 = "{}ns".format(skew_polarity.skew_1 * 8)
    skew_polarity.skew_2 = "{}ns".format(skew_polarity.skew_2 * 8)
    skew_polarity.skew_3 = "{}ns".format(skew_polarity.skew_3 * 8)

    skew_polarity.pol_0 = "{}".format(skew_polarity.pol_0)
    skew_polarity.pol_1 = "{}".format(skew_polarity.pol_1)
    skew_polarity.pol_2 = "{}".format(skew_polarity.pol_2)
    skew_polarity.pol_3 = "{}".format(skew_polarity.pol_3)

    skew_polarity.AB_crossover = "AB {}".format(skew_polarity.AB_crossover)
    skew_polarity.CD_crossover = "CD {}".format(skew_polarity.CD_crossover)

    print(skew_polarity.skew_0)
    print(skew_polarity.skew_1)
    print(skew_polarity.skew_2)
    print(skew_polarity.skew_3)
    print(skew_polarity.pol_0)
    print(skew_polarity.pol_1)
    print(skew_polarity.pol_2)
    print(skew_polarity.pol_3)
    print(skew_polarity.AB_crossover)
    print(skew_polarity.CD_crossover)
    print("VALID == {}".format(skew_polarity.valid))  

    return skew_polarity

def save_data(result, skew_polarity_result, VCT_result):
    """
    Saves data to a log file
    """
    file1 = open("result.txt", "a")

    file1.write("\n")
    for x in range(0, 5):
        file1.write("{}, {}, {}, {} \n".format(result.channel_0[x], result.channel_1[x], result.channel_2[x], result.channel_3[x]))
    
    file1.close()

    file2 = open("vct.txt", "a")

    file2.write("\n")
    file2.write("{}, {}, {}, {}\n".format(VCT_result.length_0, VCT_result.length_1, VCT_result.length_2, VCT_result.length_3))
    file2.write("{}, {}, {}, {}\n".format(VCT_result.faults[0], VCT_result.faults[1], VCT_result.faults[2], VCT_result.faults[3]))

    file2.close()
    
def cable_sweep():
    pass

def fake_result():
    results = Measurments()

    for x in range(0,5):
        results.channel_0.append(MeasurePoint(0, 0))
        results.channel_1.append(MeasurePoint(0, 0))
        results.channel_2.append(MeasurePoint(0, 0))
        results.channel_3.append(MeasurePoint(0, 0))

    return results

def packet_generator(test_length):
    diagnostics = CableDiagnostics()
    diagnostics.enable_packet_gen(test_length)
    #diagnostics.test()