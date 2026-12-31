

https://github.com/user-attachments/assets/75d850bc-8873-431d-9e11-432968b7627f

### Introduction

One of my goals for 2027 is to learn more about hardware, circuits, and linux, and Raspberry Pi projects seem like a fun way to do this. 
I saw some RGB LED matrix board ads online, and these seem like a great introduction since there's minimal circuitry but potential to create some cool 
and advanced projects. 

### Hardware

Raspberry Pi Zero WH: https://www.electrokit.com/en/raspberry-pi-zero-wh-kort-med-inlodd-header

Adafruit RGB Matrix Bonnet: https://www.electrokit.com/en/adafruit-rgb-matrix-bonnet-for-raspberry-pi

Waveshare 40x80 RGB LED Matrix: https://www.electrokit.com/en/fullfargs-panel-4mm-rgb-led-matris-80x40px-320x160mm-p4

FNIRSI DPS-150 Adjustable PSU: https://mrsmart.no/programmerbar-laboratoriestromforsyning-30v-5a-150w-id1192

Soldering iron: https://www.kjell.com/no/produkter/elektro-og-verktoy/verktoy/lodding/loddebolter/luxorparts-loddeboltsett-30-w-p40060?srsltid=AY6E961rOGL32OFK0J9vhZ6Z7AUWb4oYUZf18S_CJbRunSxW-fCQInr8EaA

### Setup:

## Components:

First, for any display bigger than 32x64, the e-pad must be soldered to the 8-pad on the Adafruit matrix bonnet: 

<img width="1908" height="1558" alt="20261231_105548" src="https://github.com/user-attachments/assets/aed6ee6f-0010-42b4-9e27-c1a4caf38792" />

Next, connect the Adafruit RGB Matrix Bonnet to the Pi Zero. The bonnet should be oriented so that it sits directly above the Pi card:

<img width="1908" height="1897" alt="20261231_103158" src="https://github.com/user-attachments/assets/4d3611c4-0f9d-40bd-97eb-9c603b5ab8b5" /> <img width="1908" height="1922" alt="20261231_103217" src="https://github.com/user-attachments/assets/3525ec17-29c3-449b-bc4c-90bc81882de1" />

Next, connect them to the RGB Matrix  board through the port on the Adafruit bonnet:

<img width="1908" height="1904" alt="20261231_103450" src="https://github.com/user-attachments/assets/d3a82c43-24e1-43ad-8e2c-972b7bb3f00c" />

Finally, power the RGB Matrix board externally. This can be done through the rPi 5v input/adafruit bonnet output, but i chose to do this externally using an adjustable PSU.
The most important thing is that voltage is limited to 5v so it doesn't fry. An allowed amperage of 3-4 is recommended, but for this project specifically it usually only draws around
1.5A at most.

<img width="4032" height="1908" alt="20261231_103426" src="https://github.com/user-attachments/assets/bd90e62d-657a-4aca-b8c7-a870ea671887" />

## Software:

To install everything from scratch, first make sure the Pi is up to date, and then set up a python virtual environment:

```bash
python3 -m venv env --system-site-packages
source env/bin/activate
```
Next, run the adafruit installer:

```bash
pip3 install adafruit-python-shell
wget https://github.com/adafruit/Raspberry-Pi-Installer-Scripts/raw/main/rgb-matrix.py
sudo -E env PATH=$PATH python3 rgb-matrix.py
```

This also fetches the hzeller rpi-rgb--matrix library, which is what we will be using, and which contains lots of useful example code.

Last, run the demo test to make sure everything is set up correctly. If it is, the rgb matrix board should show a spinning square:

```bash
cd ~/rpi-rgb-led-matrix
sudo ./examples-api-use/demo -D0 --led-rows=40 --led-cols=80 --led-gpio-mapping=adafruit-hat --led-slowdown-gpio=1 --led-no-hardware-pulse
```

https://github.com/user-attachments/assets/56cd7e0e-ed3e-432b-be28-ad24eb86cb7b


## API & Requests: TODO

## Drawing on display: TODO

https://github.com/user-attachments/assets/ebb3e010-72ed-4101-881f-15bd59e1eff9


https://github.com/user-attachments/assets/322bdf46-09bb-4705-bba7-78be758d49fb


