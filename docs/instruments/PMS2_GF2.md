---
pageClass: instrument-page multispectral-class
instrumentId: "PMS2_GF2"
isHome: true

layout: home

hero:
  name: "PMS-2"
  text: "Panchromatic and Multispectral Camera 2"
  tagline: "Gaofen-2"
  image:
    src: /satellite.jpg
    alt: satellite platform
  actions:
    - theme: alt
      text: 🡰 Back to Search Instruments
      link: /instruments/

---

## Summary

<InstrumentSection instrument-id="PMS2_GF2" section="summary" />

> [!NOTE]
> Two identical panchromatic and multispectral cameras (PMS1 and PMS2) are mounted side by side and together cover a 45 km swath. Band limits and nadir GSDs follow the Gaofen-2 sheet of the USGS 2020 JACIE Remote Sensing Satellite Compendium, which rounds them to 0.8 m panchromatic and 3.2 m multispectral; the manufacturer (CAST) gives 0.81 m and 3.24 m. Centre wavelengths and bandwidths are derived from the limits. The two cameras have their own spectral responses, distributed by CRESDA, so no single SRF CSV is included.

<InstrumentTabs instrument-id="PMS2_GF2" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.PMS2_GF2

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
