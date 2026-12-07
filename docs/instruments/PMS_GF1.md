---
pageClass: instrument-page multispectral-class
instrumentId: "PMS_GF1"
isHome: true

layout: home

hero:
  name: "PMS"
  text: "Panchromatic and Multispectral Camera"
  tagline: "Gaofen-1"
  image:
    src: /satellite.jpg
    alt: satellite platform
  actions:
    - theme: alt
      text: 🡰 Back to Search Instruments
      link: /instruments/

---

## Summary

<InstrumentSection instrument-id="PMS_GF1" section="summary" />

> [!NOTE]
> Two identical panchromatic and multispectral cameras (PMS1 and PMS2) are mounted side by side and together cover a 60 km swath. Band limits and nadir GSDs (2 m panchromatic, 8 m multispectral) follow the Gaofen-1 sheet of the USGS 2020 JACIE Remote Sensing Satellite Compendium; centre wavelengths and bandwidths are derived from the limits. The two cameras have their own spectral responses, distributed by CRESDA, so no single SRF CSV is included. The follow-on Gaofen-1 02/03/04 satellites, launched in 2018, carry a camera with the same nominal bands and are not covered by this record.

<InstrumentTabs instrument-id="PMS_GF1" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.PMS_GF1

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
