---
pageClass: instrument-page hyperspectral-class
instrumentId: "HYC_PRISMA"
isHome: true

layout: home

hero:
  name: "HYC"
  text: "Hyperspectral Camera"
  tagline: "PRISMA"
  image:
    src: /satellite.jpg
    alt: satellite platform
  actions:
    - theme: alt
      text: 🡰 Back to Search Instruments
      link: /instruments/

---

## Summary

<InstrumentSection instrument-id="HYC_PRISMA" section="summary" />

> [!NOTE]
> PRISMA (PRecursore IperSpettrale della Missione Applicativa) is a mission of the Italian Space Agency (ASI). The hyperspectral camera shares its telescope with a 5 m panchromatic camera (PAN_PRISMA) that images the same scene. ASI gives 240 bands with partial spectral overlap: 66 VNIR bands (400-1010 nm) and 174 SWIR bands (920-2505 nm), with a spectral resolution better than 14 nm. Band center wavelengths and FWHM are only provided in the metadata of each product, so no band table is included. Data access opened to users on 2020-05-21. Products are free of charge for registered users under the PRISMA data licence, which does not allow redistribution of original products.

<InstrumentTabs instrument-id="HYC_PRISMA" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.HYC_PRISMA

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
