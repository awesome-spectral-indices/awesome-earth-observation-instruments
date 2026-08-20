---
pageClass: instrument-page multispectral-class
instrumentId: "SPACEVIEW110_WV4"
isHome: true

layout: home

hero:
  name: "SpaceView-110"
  text: "SpaceView-110 Imaging System"
  tagline: "WorldView-4"
  image:
    src: /satellite.jpg
    alt: satellite platform
  actions:
    - theme: alt
      text: 🡰 Back to Search Instruments
      link: /instruments/

---

## Summary

<InstrumentSection instrument-id="SPACEVIEW110_WV4" section="summary" />

> [!NOTE]
> WorldView-4 was lost after a control moment gyroscope failure on 2019-01-07. Nominal band intervals and nadir ground sample distances follow the current Vantor WorldView-4 datasheet. Band identifiers use the channel names published in the datasheet, with separators normalized to underscores. Published Vantor specifications do not provide a tabular spectral response function.

<InstrumentTabs instrument-id="SPACEVIEW110_WV4" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.SPACEVIEW110_WV4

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
