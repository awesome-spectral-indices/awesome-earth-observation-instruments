---
pageClass: instrument-page multispectral-class
instrumentId: "VGT3_PROBAV"
isHome: true

layout: home

hero:
  name: "VGT-3"
  text: "Vegetation"
  tagline: "PROBA-V"
  image:
    src: /satellite.jpg
    alt: satellite platform
  actions:
    - theme: alt
      text: 🡰 Back to Search Instruments
      link: /instruments/

---

## Summary

<InstrumentSection instrument-id="VGT3_PROBAV" section="summary" />

> [!NOTE]
> VGT-3 was a miniaturized successor to the SPOT-VEGETATION instruments. Its three telescopes provided a continent-scale swath. Native nadir sampling was 100 m for the VNIR channels and 200 m for SWIR, degrading toward the swath edges; commonly distributed synthesis products use 100 m, approximately 300/333 m, or 1 km grids. The included spectral response functions are the measured central-camera responses published by VITO. Global operations ended on 2020-06-30, followed by experimental observations over Europe and Africa through 2021-10-31.

<InstrumentTabs instrument-id="VGT3_PROBAV" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.VGT3_PROBAV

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
