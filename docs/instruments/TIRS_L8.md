---
pageClass: instrument-page multispectral-class
instrumentId: "TIRS_L8"
isHome: true

layout: home

hero:
  name: "TIRS"
  text: "Thermal Infrared Sensor"
  tagline: "Landsat 8"
  image:
    src: /satellite.jpg
    alt: satellite platform
  actions:
    - theme: alt
      text: 🡰 Back to Search Instruments
      link: /instruments/

---

## Summary

<InstrumentSection instrument-id="TIRS_L8" section="summary" />

<InstrumentTabs instrument-id="TIRS_L8" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.TIRS_L8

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
