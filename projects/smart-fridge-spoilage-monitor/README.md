# Smart Refrigerator Food Spoilage Monitor

An experimental embedded edge-AI project that monitors changes in refrigerator air quality using the Sensirion SGP41 gas sensor, with temperature and humidity compensation, to identify patterns that may be associated with food deterioration.

> **Important:** This is a research prototype concept. The SGP41 is a broad VOC/NOx sensor, not a food-spoilage detector. It cannot identify a specific food or confirm that food is safe or unsafe. Outputs must be treated as prompts to inspect food, never as food-safety decisions.

## Objectives

- Acquire SGP41 raw VOC and NOx signals over I2C.
- Measure temperature and relative humidity with an external sensor such as SHT41.
- Apply Sensirion's Gas Index Algorithm and retain raw measurements.
- Build a labelled dataset under controlled storage conditions.
- Explore anomaly detection first, followed by food-specific classification only if data supports it.
- Run inference locally on an ESP32 or STM32-class controller.

## Proposed hardware

| Item | Role | Notes |
|---|---|---|
| Sensirion SGP41 | VOC and NOx sensing | Follow datasheet supply, heater, warm-up and operating conditions |
| SHT41 | Temperature and RH | Used for environmental logging and gas-index compensation |
| ESP32 DevKit | Prototype controller | I2C acquisition, logging, Wi-Fi and possible inference |
| Optional display / LEDs / buzzer | User feedback | Non-safety-critical status only |
| USB supply and enclosure | Power and mechanical | Keep sensor away from condensation and direct contact with food/liquid |

Use the SGP41 datasheet and Sensirion's official Gas Index Algorithm implementation as the primary references:
- https://sensirion.com/products/catalog/SGP41/
- https://github.com/Sensirion/gas-index-algorithm

## System architecture

```text
Refrigerator air
      |
      +--> SGP41 (raw VOC + raw NOx)
      |
      +--> SHT41 (temperature + relative humidity)
                     |
                     v
              ESP32 / STM32
       I2C acquisition and timestamps
       compensation, filtering, features
                     |
             local data logger
                     |
             dataset on PC
                     |
          model training / validation
                     |
           compact edge inference
                     |
       Normal / Change detected / Inspect
```

## Development stages

1. **Sensor bring-up:** Verify I2C communication, power, heater operation and stable sampling. Log raw SGP41 signals alongside temperature and humidity.
2. **Baseline characterization:** Record empty-fridge and normal-use data over multiple days. Mark door openings, defrost cycles, cleaning and new food additions.
3. **Controlled food trials:** Use separate, labelled containers and repeatable quantities. Record food type, storage time, temperature, handling and independently assessed condition. Include controls and replicate trials.
4. **Signal analysis:** Plot raw signals and VOC/NOx indices. Investigate baseline drift, humidity effects, door-opening transients and cross-contamination.
5. **ML baseline:** Train an anomaly detector on representative normal operating data. Split evaluation by collection session/day, not randomly by adjacent samples, to reduce data leakage.
6. **Classification research:** Only attempt food-specific classes when enough independent labelled data exists. Evaluate false alarms and missed detections.
7. **Edge deployment:** Quantize or simplify the validated model, then measure RAM, flash, inference time and performance on target hardware.

## Dataset format

Use one row per timestamp. Suggested CSV columns:

```csv
timestamp_utc,device_id,location_id,food_type,container_id,storage_hours,raw_voc,raw_nox,voc_index,nox_index,temperature_c,relative_humidity_pct,door_event,label,label_source,notes
```

Keep labels explicit and auditable. Example labels might include `baseline`, `fresh`, `change_observed`, and `independently_assessed_spoilage`. Do not label food as spoiled solely because the gas sensor changed.

## Initial ML strategy

- Start with exploratory plots and a transparent threshold/change-detection baseline.
- Compare a one-class model (for example Isolation Forest) against simple rolling statistics.
- Use features such as rolling median, standard deviation, slope, rate of change and temperature/RH context.
- Keep training and test sessions separate.
- Report precision, recall, false alarms per day and missed-event rate. Accuracy alone is insufficient for an imbalanced dataset.

## Design considerations

- The SGP41 responds to broad gas mixtures; many household sources can affect readings.
- Refrigerator air is mixed, so a cabinet-level sensor may not localize the source.
- Condensation, high humidity, cleaning agents, packaging, door openings and defrost cycles can affect readings.
- Observe sensor warm-up, conditioning and operating requirements in the datasheet.
- Do not seal the sensor in a way that prevents representative air exchange; protect it from droplets and direct condensation.
- Maintain raw data as well as processed indices to support later analysis.

## Safety and limitations

This prototype must not be used to decide whether food is safe to eat. Food safety depends on factors that a gas sensor cannot measure, including pathogens and toxins that may have no detectable signature. Follow established food storage guidance and discard food when there is doubt. Do not intentionally culture pathogens or perform unsafe spoilage experiments. Use ordinary food samples, controlled storage, hygienic handling and safe disposal.

## Current project status

- [x] Concept and architecture documented
- [x] Hardware and dataset plan documented
- [ ] SGP41 hardware bring-up
- [ ] Real sensor data collection
- [ ] Baseline model and validation
- [ ] Edge deployment and performance measurements

No physical prototype or spoilage-detection performance is claimed at this stage.
