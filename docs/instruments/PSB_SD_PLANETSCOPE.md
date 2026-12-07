---
pageClass: instrument-page multispectral-class
instrumentId: "PSB_SD_PLANETSCOPE"
isHome: true

layout: home

hero:
  name: "PSB.SD"
  text: "SuperDove Imager"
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

<InstrumentSection instrument-id="PSB_SD_PLANETSCOPE" section="summary" />

> [!NOTE]
> Third-generation PlanetScope sensor (SuperDove), an eight-band frame imager with a butcher-block filter. All PlanetScope imagery acquired since 29 April 2022 comes from PSB.SD sensors. Band limits follow Table 2-A of the PlanetScope Product Specifications (June 2026); the Green (green II) lower limit, misprinted there, is 547 nm as on Planet's PlanetScope documentation page. Centre wavelengths and bandwidths are derived from the limits. Planet gives the nadir GSD as 3.7-4.2 m depending on altitude, so no single per-band GSD is recorded; orthorectified products are resampled to 3 m. Planet states that PSB.SD satellites started producing imagery in mid-March 2020 without giving a day, so the start date is nominal. Planet publishes relative spectral responses per satellite through its support site rather than as a single sensor-level table, so no SRF CSV is included.

<InstrumentTabs instrument-id="PSB_SD_PLANETSCOPE" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.PSB_SD_PLANETSCOPE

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
