from django import forms
from .communication_PHY import *

class SettingsForm(forms.Form):
    """
    Class for creating the settings form
    This form is genereted for the settings view
    """

    MODE_SELECT = (
    ('0', 'Maximum Peak'),
    ('1', 'First Peak'),
    ('2', 'Offset'),
    ('3', 'Sample Point')
    )

    TRANSMITTER_CHANNEL_SELECT = (
        ('0', 'Same Channel'),
        ('4', 'Channel 0'),
        ('5', 'Channel 1'),
        ('6', 'Channel 2'),
        ('7', 'Channel 3')
    )

    NUMBER_OF_SAMPLE = (
        ('0', '2 samples'),
        ('1', '4 samples'),
        ('2', '8 samples'),
        ('3', '16 samples'),
        ('4', '32 samples'),
        ('5', '64 samples'),
        ('6', '128 samples'),
        ('7', '256 samples')
    )

    TRANSMIT_PULSE_WIDTH = (
        ('0', 'Full pulse (128ns)'),
        ('1', '3/4 pulse'),
        ('2', '1/2 pulse'),
        ('3', '1/4 pulse')
    )

    TRANSMIT_PULSE_AMPLITUDE = (
        ('0', 'Full amplitude'),
        ('1', '3/4 amplitude'),
        ('2', '1/2 amplitude'),
        ('3', '1/4 amplitude')
    )

    VOLTAGE_THRESHOLDS = (
    ('0', '0.00 mV'),
    ('1', '7.81 mV'),('2', '15.63 mV'),('3', '23.44 mV'),('4', '31.25 mV'),
    ('5', '39.06 mV'),('6', '46.88 mV'),('7', '54.69 mV'),('8', '62.50 mV'),
    ('9', '70.31 mV'),('10', '78.13 mV'),('11', '85.94 mV'),('12', '93.75 mV'),
    ('13', '101.56 mV'),('14', '109.38 mV'),('15', '117.19 mV'),('16', '125.00 mV'),
    ('17', '132.81 mV'),('18', '140.63 mV'),('19', '148.44 mV'),('20', '156.25 mV'),
    ('21', '164.06 mV'),('22', '171.88 mV'),('23', '179.69 mV'),('24', '187.50 mV'),
    ('25', '195.31 mV'),('26', '203.13 mV'),('27', '210.94 mV'),('28', '218.75 mV'),
    ('29', '226.56 mV'),('30', '234.38 mV'),('31', '242.19 mV'),('32', '250.00 mV'),
    ('33', '257.81 mV'),('34', '265.63 mV'),('35', '273.44 mV'),('36', '281.25 mV'),
    ('37', '289.06 mV'),('38', '296.88 mV'),('39', '304.69 mV'),('40', '312.50 mV'),
    ('41', '320.31 mV'),('42', '328.13 mV'),('43', '335.94 mV'),('44', '343.75 mV'),
    ('45', '351.56 mV'),('46', '359.38 mV'),('47', '367.19 mV'),('48', '375.00 mV'),
    ('49', '382.81 mV'),('50', '390.63 mV'),('51', '398.44 mV'),('52', '406.25 mV'),
    ('53', '414.06 mV'),('54', '421.88 mV'),('55', '429.69 mV'),('56', '437.50 mV'),
    ('57', '445.31 mV'),('58', '453.13 mV'),('59', '460.94 mV'),('60', '468.75 mV'),
    ('61', '476.56 mV'),('62', '484.38 mV'),('63', '492.19 mV'),('64', '500.00 mV'),
    ('65', '507.81 mV'),('66', '515.63 mV'),('67', '523.44 mV'),('68', '531.25 mV'),
    ('69', '539.06 mV'),('70', '546.88 mV'),('71', '554.69 mV'),('72', '562.50 mV'),
    ('73', '570.31 mV'),('74', '578.13 mV'),('75', '585.94 mV'),('76', '593.75 mV'),
    ('77', '601.56 mV'),('78', '609.38 mV'),('79', '617.19 mV'),('80', '625.00 mV'),
    ('81', '632.81 mV'),('82', '640.63 mV'),('83', '648.44 mV'),('84', '656.25 mV'),
    ('85', '664.06 mV'),('86', '671.88 mV'),('87', '679.69 mV'),('88', '687.50 mV'),
    ('89', '695.31 mV'),('90', '703.13 mV'),('91', '710.94 mV'),('92', '718.75 mV'),
    ('93', '726.56 mV'),('94', '734.38 mV'),('95', '742.19 mV'),('96', '750.00 mV'),
    ('97', '757.81 mV'),('98', '765.63 mV'),('99', '773.44 mV'),('100', '781.25 mV'),
    ('101', '789.06 mV'),('102', '796.88 mV'),('103', '804.69 mV'),('104', '812.50 mV'),
    ('105', '820.31 mV'),('106', '828.13 mV'),('107', '835.94 mV'),('108', '843.75 mV'),
    ('109', '851.56 mV'),('110', '859.38 mV'),('111', '867.19 mV'),('112', '875.00 mV'),
    ('113', '882.81 mV'),('114', '890.63 mV'),('115', '898.44 mV'),('116', '906.25 mV'),
    ('117', '914.06 mV'),('118', '921.88 mV'),('119', '929.69 mV'),('120', '937.50 mV'),
    ('121', '945.31 mV'),('122', '953.13 mV'),('123', '960.94 mV'),('124', '968.75 mV'),
    ('125', '976.56 mV'),('126', '984.38 mV'),('127', '992.19 mV')
    )

    PEAK_DETECTION_HYSTERESIS = (
    ('0', '0.00 mV'),
    ('1', '7.81 mV'),('2', '15.63 mV'),('3', '23.44 mV'),('4', '31.25 mV'),
    ('5', '39.06 mV'),('6', '46.88 mV'),('7', '54.69 mV'),('8', '62.50 mV'),
    ('9', '70.31 mV'),('10', '78.13 mV'),('11', '85.94 mV'),('12', '93.75 mV'),
    ('13', '101.56 mV'),('14', '109.38 mV'),('15', '117.19 mV'),('16', '125.00 mV'),
    ('17', '132.81 mV'),('18', '140.63 mV'),('19', '148.44 mV'),('20', '156.25 mV'),
    ('21', '164.06 mV'),('22', '171.88 mV'),('23', '179.69 mV'),('24', '187.50 mV'),
    ('25', '195.31 mV'),('26', '203.13 mV'),('27', '210.94 mV'),('28', '218.75 mV'),
    ('29', '226.56 mV'),('30', '234.38 mV'),('31', '242.19 mV'),('32', '250.00 mV'),
    ('33', '257.81 mV'),('34', '265.63 mV'),('35', '273.44 mV'),('36', '281.25 mV'),
    ('37', '289.06 mV'),('38', '296.88 mV'),('39', '304.69 mV'),('40', '312.50 mV'),
    ('41', '320.31 mV'),('42', '328.13 mV'),('43', '335.94 mV'),('44', '343.75 mV'),
    ('45', '351.56 mV'),('46', '359.38 mV'),('47', '367.19 mV'),('48', '375.00 mV'),
    ('49', '382.81 mV'),('50', '390.63 mV'),('51', '398.44 mV'),('52', '406.25 mV'),
    ('53', '414.06 mV'),('54', '421.88 mV'),('55', '429.69 mV'),('56', '437.50 mV'),
    ('57', '445.31 mV'),('58', '453.13 mV'),('59', '460.94 mV'),('60', '468.75 mV'),
    ('61', '476.56 mV'),('62', '484.38 mV'),('63', '492.19 mV')
    )

    PACKET_BURST =(
    ('0', 'Continuous'),('1', '1'),('2', '2'),('3', '3'),('4', '4'),('5', '5'),('6', '6'),('7', '7'),
    ('8', '8'),('9', '9'),('10', '10'),('11', '11'),('12', '12'),('13', '13'),('14', '14'),('15', '15'),
    ('16', '16'),('17', '17'),('18', '18'),('19', '19'),('20', '20'),('21', '21'),('22', '22'),('23', '23'),
    ('24', '24'),('25', '25'),('26', '26'),('27', '27'),('28', '28'),('29', '29'),('30', '30'),('31', '31'),
    ('32', '32'),('33', '33'),('34', '34'),('35', '35'),('36', '36'),('37', '37'),('38', '38'),('39', '39'),
    ('40', '40'),('41', '41'),('42', '42'),('43', '43'),('44', '44'),('45', '45'),('46', '46'),('47', '47'),
    ('48', '48'),('49', '49'),('50', '50'),('51', '51'),('52', '52'),('53', '53'),('54', '54'),('55', '55'),
    ('56', '56'),('57', '57'),('58', '58'),('59', '59'),('60', '60'),('61', '61'),('62', '62'),('63', '63'),
    ('64', '64'),('65', '65'),('66', '66'),('67', '67'),('68', '68'),('69', '69'),('70', '70'),('71', '71'),
    ('72', '72'),('73', '73'),('74', '74'),('75', '75'),('76', '76'),('77', '77'),('78', '78'),('79', '79'),
    ('80', '80'),('81', '81'),('82', '82'),('83', '83'),('84', '84'),('85', '85'),('86', '86'),('87', '87'),
    ('88', '88'),('89', '89'),('90', '90'),('91', '91'),('92', '92'),('93', '93'),('94', '94'),('95', '95'),
    ('96', '96'),('97', '97'),('98', '98'),('99', '99'),('100', '100'),('101', '101'),('102', '102'),('103', '103'),
    ('104', '104'),('105', '105'),('106', '106'),('107', '107'),('108', '108'),('109', '109'),('110', '110'),('111', '111'),
    ('112', '112'),('113', '113'),('114', '114'),('115', '115'),('116', '116'),('117', '117'),('119', '119'),('120', '120'),
    ('121', '121'),('122', '122'),('123', '123'),('124', '124'),('125', '125'),('126', '126'),('127', '127'),('128', '128'),
    ('129', '129'),('130', '130'),('131', '131'),('132', '132'),('134', '134'),('135', '135'),('136', '136'),('137', '137'),
    ('138', '138'),('139', '139'),('140', '140'),('141', '141'),('142', '142'),('143', '143'),('144', '144'),('145', '145'),
    ('146', '146'),('147', '147'),('148', '148'),('149', '149'),('151', '151'),('152', '152'),('153', '153'),('154', '154'),
    ('155', '155'),('156', '156'),('157', '157'),('158', '158'),('159', '159'),('160', '160'),('161', '161'),('162', '162'),
    ('163', '163'),('164', '164'),('165', '165'),('166', '166'),('167', '167'),('168', '168'),('169', '169'),('170', '170'),
    ('171', '171'),('172', '172'),('173', '173'),('174', '174'),('175', '175'),('176', '176'),('177', '177'),('178', '178'),
    ('179', '179'),('180', '180'),('181', '181'),('182', '182'),('183', '183'),('184', '184'),('185', '185'),('186', '186'),
    ('187', '187'),('188', '188'),('189', '189'),('190', '190'),('191', '191'),('192', '192'),('193', '193'),('194', '194'),
    ('195', '195'),('196', '196'),('197', '197'),('198', '198'),('199', '199'),('200', '200'),('201', '201'),('202', '202'),
    ('203', '203'),('204', '204'),('205', '205'),('206', '206'),('207', '207'),('208', '208'),('209', '209'),('210', '210'),
    ('211', '211'),('212', '212'),('213', '213'),('214', '214'),('215', '215'),('216', '216'),('217', '217'),('218', '218'),
    ('219', '219'),('220', '220'),('221', '221'),('222', '222'),('223', '223'),('224', '224'),('225', '225'),('226', '226'),
    ('227', '227'),('228', '228'),('229', '229'),('230', '230'),('231', '231'),('232', '232'),('233', '233'),('234', '234'),
    ('235', '235'),('236', '236'),('237', '237'),('238', '238'),('239', '239'),('240', '240'),('241', '241'),('242', '242'),
    ('243', '243'),('244', '244'),('245', '245'),('246', '246'),('247', '247'),('248', '248'),('249', '249'),('250', '250'),
    ('251', '251'),('252', '252'),('253', '253'),('254', '254'),('255', '255')
    )


    # Page 5 Register 23 VCT control
    channel_select = forms.CharField(label="Transmitter Channel Select", widget=forms.Select(choices=TRANSMITTER_CHANNEL_SELECT), required=False)
    averaged_samples = forms.CharField(label="Number of samples averaged", widget=forms.Select(choices=NUMBER_OF_SAMPLE), required=False)
    mode_select = forms.CharField(label="Mode", widget=forms.Select(choices=MODE_SELECT), required=False)
    detection_hysteresis = forms.CharField(label="Peak detection hysteresis", widget=forms.Select(choices=PEAK_DETECTION_HYSTERESIS), required=False)

    # Page 5 Register 25 thresholds
    cross_positive_over_30 = forms.CharField(label="Cross Pair Positive Threshold > 30m", widget=forms.Select(choices=VOLTAGE_THRESHOLDS), required=False)
    cross_positive_under_30 = forms.CharField(label="Cross Pair Positive Threshold < 30m", widget=forms.Select(choices=VOLTAGE_THRESHOLDS), required=False)

    # Page 5 Register 26 thresholds
    same_positive_10m = forms.CharField(label="Same-Pair Positive Threshold < 10m", widget=forms.Select(choices=VOLTAGE_THRESHOLDS), required=False, initial=0)
    same_positive_10m_50m = forms.CharField(label="Same-Pair Positive Threshold 10m - 50m", widget=forms.Select(choices=VOLTAGE_THRESHOLDS), required=False, initial=0)

    # Page 5 Register 27 thresholds
    same_positive_50m_110m = forms.CharField(label="Same-Pair Positive Threshold 50m - 110m", widget=forms.Select(choices=VOLTAGE_THRESHOLDS), required=False, initial=0)
    same_positive_110m_140m = forms.CharField(label="Same-Pair Positive Threshold 110m - 140m", widget=forms.Select(choices=VOLTAGE_THRESHOLDS), required=False, initial=0)

    # Page 5 Register 28 Impedance Positive Threshold 4 and Transmit Pulse Control
    same_positive_140m = forms.CharField(label="Same-Pair Positive Threshold 140m", widget=forms.Select(choices=VOLTAGE_THRESHOLDS), required=False, initial=0)
    peak_select = forms.BooleanField(label="Enable last peak", required=False)
    break_select = forms.BooleanField(label="Enable break link", required=False)
    measure_point = forms.BooleanField(label="Measure distance at actual maximum amplitude", required=False)
    pulse_width = forms.CharField(label="Transmit pulse width", widget=forms.Select(choices=TRANSMIT_PULSE_WIDTH), required=False)
    pulse_amplitude = forms.CharField(label="Transmit pulse amplitude", widget=forms.Select(choices=TRANSMIT_PULSE_AMPLITUDE), required=False)

    # Page 6, Register 16
    packet_burst = forms.CharField(label="Packet Burst", widget=forms.Select(choices=PACKET_BURST), required=False)
    crc_checker = forms.BooleanField(label="Enable CRC checker", required=False)
    packet_gen = forms.BooleanField(label="Enable packet generator", required=False)
    payload = forms.BooleanField(label="Enable For 10/100/1000 Mbps = A5, 5A, A5, 5A", required=False)
    payload_length = forms.BooleanField(label="Enable for packet length 1518 bytes", required=False)

    # Page 7, Register 21
    length_units = forms.BooleanField(label="Enable for length in m", required=False)

    # Page 7, Register 25
    cross_negative_over_30 = forms.CharField(label="Cross Pair negative Threshold > 30m", widget=forms.Select(choices=VOLTAGE_THRESHOLDS), required=False)
    cross_negative_under_30 = forms.CharField(label="Cross Pair negative Threshold < 30m", widget=forms.Select(choices=VOLTAGE_THRESHOLDS), required=False)

    # Page 7, Register 26
    same_negative_10m = forms.CharField(label="Same-Pair negativeThreshold < 10m", widget=forms.Select(choices=VOLTAGE_THRESHOLDS), required=False, initial=0)
    same_negative_10m_50m = forms.CharField(label="Same-Pair negative Threshold 10m - 50m", widget=forms.Select(choices=VOLTAGE_THRESHOLDS), required=False, initial=0)

    # Page 7, Register 27
    same_negative_50m_110m = forms.CharField(label="Same-Pair negative Threshold 50m - 110m", widget=forms.Select(choices=VOLTAGE_THRESHOLDS), required=False, initial=0)
    same_negative_110m_140m = forms.CharField(label="Same-Pair negative Threshold 110m - 140m", widget=forms.Select(choices=VOLTAGE_THRESHOLDS), required=False, initial=0)

    # Page 7, Register 28
    same_negative_140m = forms.CharField(label="Same-Pair negative Threshold 140m", widget=forms.Select(choices=VOLTAGE_THRESHOLDS), required=False, initial=0)


class DiagnosticsForm(forms.Form):
    single_test = forms.BooleanField(label="One test run", required=False)

class PacketForm(forms.Form):
    test = forms.CharField(label="Duration of test (0.0166 = 1 min):", required=True)
