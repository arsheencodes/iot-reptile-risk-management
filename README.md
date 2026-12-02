# IoT-Based Reptile Risk Management System for Farmers

Published in **International Journal of Scientific Research and Engineering Development (IJSRED)**, Vol. 8, Issue 2, Mar–Apr 2025 (Pages 1025–1031, ISSN: 2581-7175).  
**Authors:** Arsheen Khadeeja, Dr. N. Sambasiva Rao, R. Raghunadha Sastry, B. Eedukondalu

---

## Overview

An off-grid, multi-sensor IoT and Edge AI safety system designed to detect venomous snakes in agricultural fields in real time and provide emergency post-bite temperature monitoring for farmers.

### Key Capabilities
- **Multi-Sensor Detection Pipeline:** Combines a PIR motion sensor, Raspberry Pi Camera, thermal camera, acoustic hissing sensor, and a TensorFlow Lite detection model on **Raspberry Pi 4**.
- **Local & Remote Alerting:** Triggers immediate local **buzzer + LED** warnings and sends mobile notifications via an **ESP8266** Wi-Fi module.
- **Post-Bite Temperature Monitoring:** An **Arduino Nano** interfaced with an **MLX90614** infrared temperature sensor and 16x2 LCD monitors human body temperature and signals unsafe readings (`< 20.0 °C` or `> 40.0 °C`) back to the Raspberry Pi over GPIO.
- **Off-Grid Power:** Powered by a **solar panel** with **lithium-ion battery backup** for field deployment without grid power.

---

## Hardware Architecture & Pin Mapping

### Raspberry Pi 4 (BCM GPIO)
| Component | GPIO Pin | Direction |
| :--- | :--- | :--- |
| PIR Motion Sensor | GPIO 17 | Input |
| Buzzer | GPIO 18 | Output |
| LED | GPIO 27 | Output |
| Arduino Nano Trigger | GPIO 22 | Output |
| Arduino Nano Status | GPIO 23 | Input |

### Arduino Nano (Temperature Module)
| Component | Pin | Notes |
| :--- | :--- | :--- |
| Trigger from Raspberry Pi | D2 | Input |
| Status to Raspberry Pi | D3 | Output (`HIGH` = Danger, `LOW` = Safe) |
| Buzzer | D4 | Output |
| LED | D5 | Output |
| 16x2 LCD (`rs, en, d4–d7`) | D7–D12 | Displays temperature & safety status |
| MLX90614 Thermal Sensor | I2C (`SDA/SCL`) | Reads object temperature in °C |

---

## Repository Structure

```text
iot-reptile-risk-management/
├── raspberry_pi/
│   └── snake_detection.py    # PIR monitoring, camera capture, dataset test, GPIO alerts
├── arduino_nano/
│   └── temp_monitor.ino      # MLX90614 temperature threshold monitoring & LCD/GPIO alerts
├── requirements.txt
└── README.md
```

---

## Citation

> Arsheen Khadeeja, N. Sambasiva Rao, R. Raghunadha Sastry, and B. Eedukondalu, *"Reptile Risk Management for Farmers,"* International Journal of Scientific Research and Engineering Development (IJSRED), Vol. 8, Issue 2, pp. 1025–1031, Mar–Apr 2025.
