# Ethernet cable diagnostics

A Raspberry Pi test platform that finds faults in Ethernet cables, using the cable diagnostics built into an Ethernet chip.

I built it for my [master's thesis](https://www.diva-portal.org/smash/get/diva2:1772557/FULLTEXT01.pdf) at Mälardalen University.

<img src="img/TDR_PULSE004.png" alt="Oscilloscope picture with a square pulse on the left and a smaller, rounded echo on the right" width="600">

*A test pulse (left) and its echo from the cable (right)*

## How it works

1. The chip sends a short pulse down a wire pair and measures the echo. This is called time domain reflectometry (TDR).
2. The size and timing of the echo show what kind of fault it is and how far away it is.
3. The Raspberry Pi reads the result from the chip over MDIO, using two of its GPIO pins.
4. A web page shows the result for each wire pair: OK, open, shorted within the pair or shorted to another pair.

The web page also has settings for the pulse and the detection thresholds. A packet generator in the chip can be used to look for errors over longer tests.

The web app is written in Python with Django. The chip is a Marvell 88E6341/88E6141 Ethernet switch with built-in PHYs.

## Results

Every open or shorted pair in the longer cables was found, and located to within about ±1 m. Soft faults, such as a broken shield or an untwisted pair, were not always detected. The thesis has the details.

## Folders

| Folder | Contents |
|---|---|
| `thesisSite` | The web app. The code that talks to the chip is in `diagnostics/functions` |
| `TestData` | Measurements on cables up to 130 m, as text files and Excel sheets |
| `img` | Oscilloscope pictures and screenshots |

## Run it

You need a Raspberry Pi connected to the chip's MDIO pins. The code uses GPIO 16 for the clock and GPIO 20 for the data.

```bash
pip install django matplotlib numpy pyrpio
cd thesisSite
python manage.py runserver
```

Then open http://127.0.0.1:8000/diagnostics/ in a browser.

## Limitations

This is a prototype from a thesis project. The page does not show the skew and polarity results, because of a bug in how the code reads them.
