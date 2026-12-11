---
pageClass: instrument-page multispectral-class
instrumentId: "WFV_GF1"
isHome: true

layout: home

hero:
  name: "WFV"
  text: "Wide Field of View Camera"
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

<InstrumentSection instrument-id="WFV_GF1" section="summary" />

> [!NOTE]
> Four identical wide-field cameras (WFV1 to WFV4), mounted at different across-track angles, together cover an 800 km swath. Band limits and the 16 m nadir GSD follow the Gaofen-1 sheet of the USGS 2020 JACIE Remote Sensing Satellite Compendium and the USGS system characterization report; centre wavelengths and bandwidths are derived from the limits. Each of the four cameras has its own spectral response, distributed by CRESDA, so no single SRF CSV is included. The later Gaofen-6 WFV is a different, eight-band instrument and is not covered by this record.

<InstrumentTabs instrument-id="WFV_GF1" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.WFV_GF1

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
