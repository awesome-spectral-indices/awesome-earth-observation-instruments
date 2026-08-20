---
pageClass: instrument-page other-class
instrumentId: "WV60_WV1"
isHome: true

layout: home

hero:
  name: "WV60"
  text: "WorldView-60 Camera"
  tagline: "WorldView-1"
  image:
    src: /satellite.jpg
    alt: satellite platform
  actions:
    - theme: alt
      text: 🡰 Back to Search Instruments
      link: /instruments/

---

## Summary

<InstrumentSection instrument-id="WV60_WV1" section="summary" />

> [!NOTE]
> WV60 is a panchromatic-only pushbroom camera. Its nominal band interval, nadir ground sample distance, and swath width follow the current Vantor WorldView-1 datasheet. The datasheet does not provide a tabular spectral response function.

<InstrumentTabs instrument-id="WV60_WV1" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.WV60_WV1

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
