---
pageClass: instrument-page hyperspectral-class
instrumentId: "HSI_ENMAP"
isHome: true

layout: home

hero:
  name: "HSI"
  text: "Hyperspectral Imager"
  tagline: "EnMAP"
  image:
    src: /satellite.jpg
    alt: satellite platform
  actions:
    - theme: alt
      text: 🡰 Back to Search Instruments
      link: /instruments/

---

## Summary

<InstrumentSection instrument-id="HSI_ENMAP" section="summary" />

> [!NOTE]
> The Environmental Mapping and Analysis Program (EnMAP) is a German mission managed by the DLR Space Agency, with GFZ Potsdam as science lead. The HSI is a pushbroom imager with a VNIR and a SWIR prism spectrometer. Routine operations started on 2022-11-02. Band center wavelengths and FWHM come from the official EnMAP spectral bands table (band averages representative of L1B data from March 2023); the values of a specific product are given in its metadata. Data are free of charge for registered users under the EnMAP data license. The IFOV is the official 9.5 arcsec converted to microradians.

<InstrumentTabs instrument-id="HSI_ENMAP" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.HSI_ENMAP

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
