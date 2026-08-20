---
pageClass: instrument-page multispectral-class
instrumentId: "HRVIR_SPOT4"
isHome: true

layout: home

hero:
  name: "HRVIR"
  text: "High Resolution Visible and Infrared"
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

<InstrumentSection instrument-id="HRVIR_SPOT4" section="summary" />

> [!NOTE]
> SPOT-4 carried two independently programmable HRVIR instruments. Each unit covered 60 km, while both units together covered 117 km. The 10 m monospectral mode used the red spectral interval and was alternative to the 20 m four-band multispectral mode. SPOT-4 acquired its final Take5 images on 2013-06-19 and was switched off during de-orbiting on 2013-06-29.

<InstrumentTabs instrument-id="HRVIR_SPOT4" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.HRVIR_SPOT4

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
