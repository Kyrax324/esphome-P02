# P02-WS2815 - Livingroom Ceiling Light

## Hardware
- **Board**: ESP32-S3-DevKitC-1
- **LED Strip**: WS2815 (12V), 92 LEDs/meter, 10mm width
- **Length**: 6.1m (588 LEDs total)
- **GPIO Pin**: GPIO16

## Software Versions
- **ESPHome**: 2025.10.3
- **Framework**: ESP-IDF
- **Protocol**: WS2812 (WS2815 compatible)
- **Python**: 3.13 or earlier (ESPHome doesn't support 3.14 yet)

## Setup
```bash
# Install Python 3.13 if needed
brew install python@3.13

# Install ESPHome with Python 3.13
pipx install esphome --python /opt/homebrew/bin/python3.13

# Run ESPHome
esphome run index.yaml --device OTA
```

## Configuration
- **Main Config**: `index.yaml`
- **Secrets**: `secrets.yaml`
- **Effects**: `effects/` folder
  - `jarvis.yaml` - J.A.R.V.I.S. startup animation
  - `breathing.yaml` - Breathing light effect
  - `runway.yaml` - Smart runway chase effect

## Features
- Full RGB control
- Custom effects (modular)
- Zone control (1-300, 301-588)
- Web server on port 80
- OTA updates
- Home Assistant API integration

## Notes
- WS2815 is 12V powered, no power injection needed for 6.1m
- Gamma correction: 1.8
- Color correction: 70% (to prevent overheating)
- All custom effects support dynamic color control
