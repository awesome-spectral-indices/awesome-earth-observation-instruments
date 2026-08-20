---
pageClass: instrument-page other-class
instrumentId: "HRS_SPOT5"
isHome: true

layout: home

hero:
  name: "HRS"
  text: "High Resolution Stereoscopic"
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

<InstrumentSection instrument-id="HRS_SPOT5" section="summary" />

> [!NOTE]
> HRS was a panchromatic along-track stereo instrument with forward- and backward-looking telescopes for digital elevation model production. Its imagery sampled approximately 10 m across-track and 5 m along-track; the scalar band GSD records the coarser 10 m dimension. The stereo acquisition swath was 120 km.

<InstrumentTabs instrument-id="HRS_SPOT5" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.HRS_SPOT5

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
