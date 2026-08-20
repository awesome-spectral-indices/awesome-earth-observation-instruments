---
pageClass: instrument-page multispectral-class
instrumentId: "NAOMI_SPOT7"
isHome: true

layout: home

hero:
  name: "NAOMI"
  text: "New AstroSat Optical Modular Instrument"
  tagline: "SPOT-7 (Azersky)"
  image:
    src: /satellite.jpg
    alt: satellite platform
  actions:
    - theme: alt
      text: 🡰 Back to Search Instruments
      link: /instruments/

---

## Summary

<InstrumentSection instrument-id="NAOMI_SPOT7" section="summary" />

> [!NOTE]
> SPOT-7 was transferred to Azercosmos in December 2014 and operated as Azersky. Communication ceased on 2023-03-17 and could not be restored. The five bands were acquired simultaneously and co-registered. Native nadir GSD was 2 m for panchromatic and 8 m for multispectral data, while standard products were delivered at 1.5 m and 6 m. No tabular authoritative SRF samples were publicly available.

<InstrumentTabs instrument-id="NAOMI_SPOT7" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.NAOMI_SPOT7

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
