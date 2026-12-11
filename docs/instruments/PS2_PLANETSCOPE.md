---
pageClass: instrument-page multispectral-class
instrumentId: "PS2_PLANETSCOPE"
isHome: true

layout: home

hero:
  name: "PS2"
  text: "Dove Classic Imager"
  tagline: "PlanetScope"
  image:
    src: /satellite.jpg
    alt: satellite platform
  actions:
    - theme: alt
      text: 🡰 Back to Search Instruments
      link: /instruments/

---

## Summary

<InstrumentSection instrument-id="PS2_PLANETSCOPE" section="summary" />

> [!NOTE]
> First-generation PlanetScope sensor (Dove Classic), a four-band frame imager with a split-frame VIS+NIR filter, flown on hundreds of 3U CubeSats. Band limits follow Table 2-A of the PlanetScope Product Specifications (June 2026); centre wavelengths and bandwidths are derived from those limits. Planet gives the nadir GSD as 3.0-4.1 m depending on altitude, so no single per-band GSD is recorded; orthorectified products are resampled to 3 m. The start date is the launch of the first Flock 1 satellites (January 2014); the end date is the last PS2 acquisition in the PlanetScope archive. Planet publishes relative spectral responses per satellite through its support site rather than as a single sensor-level table, so no SRF CSV is included.

<InstrumentTabs instrument-id="PS2_PLANETSCOPE" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.PS2_PLANETSCOPE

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
