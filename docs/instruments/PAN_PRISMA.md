---
pageClass: instrument-page other-class
instrumentId: "PAN_PRISMA"
isHome: true

layout: home

hero:
  name: "PAN"
  text: "Panchromatic Camera"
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

<InstrumentSection instrument-id="PAN_PRISMA" section="summary" />

> [!NOTE]
> The PRISMA panchromatic camera shares its telescope with the hyperspectral camera (HYC_PRISMA) and images the same scene at 5 m. Its nominal band interval (400-700 nm) follows the ASI mission presentation. PAN images are delivered in the same products as the hyperspectral cube. Data access opened to users on 2020-05-21. Products are free of charge for registered users under the PRISMA data licence, which does not allow redistribution of original products.

<InstrumentTabs instrument-id="PAN_PRISMA" />

## Explore it with `xeo`

```python
import xeo

instrument = xeo.instruments.PAN_PRISMA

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
