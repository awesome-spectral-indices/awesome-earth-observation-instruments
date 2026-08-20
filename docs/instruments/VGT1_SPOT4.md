---
pageClass: instrument-page multispectral-class
instrumentId: "VGT1_SPOT4"
isHome: true

layout: home

hero:
  name: "VGT-1"
  text: "Vegetation"
  tagline: "SPOT-4"
  image:
    src: /satellite.jpg
    alt: satellite platform
  actions:
    - theme: alt
      text: 🡰 Back to Search Instruments
      link: /instruments/

---

## Summary

<InstrumentSection instrument-id="VGT1_SPOT4" section="summary" />

> [!NOTE]
> VGT-1 and VGT-2 were nearly identical four-channel instruments. Their native nadir ground sampling distance was approximately 1.15 km and increased toward the swath edge; standard synthesis products were distributed on a 1 km grid. VGT-1 provided the initial SPOT-VEGETATION time series before VGT-2 became its operational successor.

<InstrumentTabs instrument-id="VGT1_SPOT4" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.VGT1_SPOT4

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
