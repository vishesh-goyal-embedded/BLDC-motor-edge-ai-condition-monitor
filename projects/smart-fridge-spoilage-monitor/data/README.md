# Data collection protocol

## Purpose

Create a traceable dataset to study whether gas-sensor trends correlate with independently observed food deterioration. Sensor readings alone are not ground-truth labels.

## Minimum recorded fields

- UTC timestamp and device identifier
- Sensor raw VOC and NOx outputs
- VOC and NOx indices, if Gas Index Algorithm is enabled
- Temperature and relative humidity
- Food type, container identifier and approximate storage duration
- Door-open, defrost, cleaning and food-added events
- Label, label source and operator notes

## Collection controls

- Begin with an empty/clean refrigerator baseline.
- Record ordinary refrigerator operation over multiple days.
- Test one food/container condition at a time where practical.
- Keep sample quantity, container geometry, sensor placement and sampling interval consistent.
- Include repeat trials and independent assessment of food condition.
- Record confounding events rather than deleting inconvenient samples.
- Separate training and test data by trial or day, not by randomly splitting neighbouring time samples.

## Label policy

Never assign a spoilage label from SGP41 readings alone. Record the independent assessment method and its limitations. Do not taste samples to determine spoilage. Follow hygienic handling and safe disposal practices.

See the CSV column proposal in the parent project README.
