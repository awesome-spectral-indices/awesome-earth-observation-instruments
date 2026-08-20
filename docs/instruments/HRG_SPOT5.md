---
pageClass: instrument-page multispectral-class
instrumentId: "HRG_SPOT5"
isHome: true

layout: home

hero:
  name: "HRG"
  text: "High Resolution Geometric"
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

<InstrumentSection instrument-id="HRG_SPOT5" section="summary" />

> [!NOTE]
> SPOT-5 carried two HRG instruments, each with a nominal 60 km swath; using both instruments together provided up to 117 km. The panchromatic detector sampled at 5 m. The 2.5 m THR super-mode was a processed product generated from two simultaneous 5 m images acquired with a half-pixel offset, not a native 2.5 m detector sampling distance.

<InstrumentTabs instrument-id="HRG_SPOT5" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.HRG_SPOT5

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
