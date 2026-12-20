# Firmware bring-up notes

This directory is reserved for the ESP32/STM32 sensor-acquisition firmware.

## Required tasks

1. Initialize I2C at a rate supported by the selected sensor breakout and bus layout.
2. Read SGP41 raw VOC and NOx signals using the official command sequence and timing from the datasheet.
3. Read temperature and relative humidity from SHT41.
4. Apply the Sensirion Gas Index Algorithm using the matching official implementation. Supply humidity compensation when configured.
5. Timestamp each sample and log raw values, processed indices, temperature, humidity and device status.
6. Detect sensor communication errors and mark invalid samples rather than silently reusing stale readings.
7. Buffer data during temporary Wi-Fi outages if wireless logging is enabled.

## Implementation guidance

- Keep sensor drivers, acquisition scheduling, logging and inference in separate modules.
- Do not invent SGP41 command timing or compensation constants; use the current datasheet and official driver/library.
- Verify the exact breakout-board voltage and logic-level requirements before wiring.
- Keep the sensor away from condensation and liquid ingress.
- Store calibration / algorithm state safely if the chosen algorithm implementation requires persistence.

## Suggested module layout

```text
firmware/
  README.md
  src/
    main.cpp
    sensor_sgp41.cpp
    sensor_sht4x.cpp
    data_logger.cpp
    feature_extractor.cpp
    inference.cpp
```

Firmware is not yet implemented or hardware-tested.
