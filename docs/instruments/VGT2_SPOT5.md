---
pageClass: instrument-page multispectral-class
instrumentId: "VGT2_SPOT5"
isHome: true

layout: home

hero:
  name: "VGT-2"
  text: "Vegetation"
  tagline: "SPOT-5"
  image:
    src: /satellite.jpg
    alt: satellite platform
  actions:
    - theme: alt
      text: 🡰 Back to Search Instruments
      link: /instruments/

---

## Summary

<InstrumentSection instrument-id="VGT2_SPOT5" section="summary" />

> [!NOTE]
> VGT-2 retained the VGT-1 spectral configuration while improving stray-light control, the MIR detector, calibration, and attitude restitution. Its native nadir ground sampling distance was approximately 1.15 km and increased toward the swath edge; standard synthesis products were distributed on a 1 km grid. SPOT-VEGETATION measurements concluded on 2014-05-31, before the end of the wider SPOT-5 mission.

<InstrumentTabs instrument-id="VGT2_SPOT5" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.VGT2_SPOT5

# Extract metadata
metadata = {
    "id": instrument.id,
    "name": instrument.name,
    "acronym": instrument.acronym,
    "type": instrument.type,
    "platform_type": instrument.platform_type,
    "platform": instrument.platform,
    "operator": instrument.operator,
    "start_date": instrument.start_date,
    "end_date": instrument.end_date,
    "status": instrument.status,
    "availability": instrument.availability,
}

# Get the bands as a pandas DataFrame (returns None if it is not available)
instrument.bands()

# Get the Spectral Response Function as a pandas DataFrame (returns None if it is not available)
instrument.srf()

# Check the available extensions
print(instrument.extension_names)
for name, extension in instrument.extensions.items():
    print(name, "->", list(extension))
```
