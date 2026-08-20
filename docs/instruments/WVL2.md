---
pageClass: instrument-page multispectral-class
instrumentId: "WVL2"
isHome: true

layout: home

hero:
  name: "WVL"
  text: "WorldView-Legion Camera"
  tagline: "WorldView Legion-2"
  image:
    src: /satellite.jpg
    alt: satellite platform
  actions:
    - theme: alt
      text: 🡰 Back to Search Instruments
      link: /instruments/

---

## Summary

<InstrumentSection instrument-id="WVL2" section="summary" />

> [!NOTE]
> The nominal band intervals and nadir ground sample distances follow the current Vantor WorldView Legion datasheet at 518 km altitude, which supersedes prelaunch values quoted for a 450 km orbit. Band identifiers use the channel names published in the datasheet, with separators normalized to underscores. No authoritative tabular spectral response samples were found.

<InstrumentTabs instrument-id="WVL2" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.WVL2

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
