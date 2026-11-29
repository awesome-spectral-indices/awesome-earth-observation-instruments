---
pageClass: instrument-page radar-class
instrumentId: "CSAR_S1C"
isHome: true

layout: home

hero:
  name: "C-SAR"
  text: "C-band Synthetic Aperture Radar"
  tagline: "Sentinel-1C"
  image:
    src: /satellite.jpg
    alt: satellite platform
  actions:
    - theme: alt
      text: 🡰 Back to Search Instruments
      link: /instruments/

---

## Summary

<InstrumentSection instrument-id="CSAR_S1C" section="summary" />

> [!NOTE]
> Sentinel-1C also carries an Automatic Identification System (AIS) receiver for ship detection. Mode resolutions are the nominal single-look values (range x azimuth); the noise-equivalent sigma zero of -22 dB is the maximum for all modes.

<InstrumentTabs instrument-id="CSAR_S1C" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.CSAR_S1C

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
