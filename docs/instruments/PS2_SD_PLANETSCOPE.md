---
pageClass: instrument-page multispectral-class
instrumentId: "PS2_SD_PLANETSCOPE"
isHome: true

layout: home

hero:
  name: "PS2.SD"
  text: "Dove-R Imager"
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

<InstrumentSection instrument-id="PS2_SD_PLANETSCOPE" section="summary" />

> [!NOTE]
> Second-generation PlanetScope sensor (Dove-R), a four-band frame imager with a butcher-block filter that places blue, green, red, and NIR stripes along track. Band limits follow Table 2-A of the PlanetScope Product Specifications (June 2026); centre wavelengths and bandwidths are derived from those limits. Planet gives the nadir GSD as 3.0-4.1 m depending on altitude, so no single per-band GSD is recorded; orthorectified products are resampled to 3 m. Planet states that the first PS2.SD satellites were launched in November 2018; the start date is Planet's only launch that month (Flock 3r on PSLV-C43). PS2.SD imagery is in the archive from March 2019 (sparsely) to the end date. Planet publishes relative spectral responses per satellite through its support site rather than as a single sensor-level table, so no SRF CSV is included.

<InstrumentTabs instrument-id="PS2_SD_PLANETSCOPE" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.PS2_SD_PLANETSCOPE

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
