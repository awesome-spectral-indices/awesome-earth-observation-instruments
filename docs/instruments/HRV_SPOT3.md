---
pageClass: instrument-page multispectral-class
instrumentId: "HRV_SPOT3"
isHome: true

layout: home

hero:
  name: "HRV"
  text: "High Resolution Visible"
  tagline: "SPOT-3"
  image:
    src: /satellite.jpg
    alt: satellite platform
  actions:
    - theme: alt
      text: 🡰 Back to Search Instruments
      link: /instruments/

---

## Summary

<InstrumentSection instrument-id="HRV_SPOT3" section="summary" />

> [!NOTE]
> SPOT-3 carried two independently programmable HRV instruments. Each unit imaged a 60 km swath in either 10 m panchromatic mode or 20 m multispectral mode; operating both units together provided a 117 km combined swath. The three multispectral bands were acquired simultaneously, whereas the panchromatic and multispectral modes were alternatives. Operations ended after a spacecraft attitude-control failure.

<InstrumentTabs instrument-id="HRV_SPOT3" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.HRV_SPOT3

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
