---
pageClass: instrument-page multispectral-class
instrumentId: "NAOMI_SPOT6"
isHome: true

layout: home

hero:
  name: "NAOMI"
  text: "New AstroSat Optical Modular Instrument"
  tagline: "SPOT-6"
  image:
    src: /satellite.jpg
    alt: satellite platform
  actions:
    - theme: alt
      text: 🡰 Back to Search Instruments
      link: /instruments/

---

## Summary

<InstrumentSection instrument-id="NAOMI_SPOT6" section="summary" />

> [!NOTE]
> The five bands are acquired simultaneously and co-registered. Published native nadir GSD is 2 m for panchromatic and 8 m for multispectral data; standard products are delivered at 1.5 m and 6 m, respectively. The band limits are the SPOT 6 measured intervals at the 1% rejection level. The user guide plots normalized spectral sensitivities but states that numeric profiles must be requested from Airbus, so no SRF CSV is included.

<InstrumentTabs instrument-id="NAOMI_SPOT6" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.NAOMI_SPOT6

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
