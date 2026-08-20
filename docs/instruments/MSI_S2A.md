---
pageClass: instrument-page multispectral-class
instrumentId: "MSI_S2A"
isHome: true

layout: home

hero:
  name: "MSI"
  text: "MultiSpectral Instrument"
  tagline: "Sentinel-2A"
  image:
    src: /satellite.jpg
    alt: satellite platform
  actions:
    - theme: alt
      text: 🡰 Back to Search Instruments
      link: /instruments/

---

## Summary

<InstrumentSection instrument-id="MSI_S2A" section="summary" />

<InstrumentTabs instrument-id="MSI_S2A" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.MSI_S2A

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
