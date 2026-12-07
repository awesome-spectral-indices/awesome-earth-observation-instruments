<p align="center">
  <a href="https://github.com/awesome-spectral-indices/awesome-earth-observation-instruments"><img src="readme/cover-picture.png" alt="Awesome Earth Observation Instruments"></a>
</p>
<p align="center">
    <em>A machine-readable catalogue of Earth observation instruments with spectral, spatial, temporal, and operational characteristics</em>
</p>
<p align="center">
<a href="https://github.com/sindresorhus/awesome" target="_blank">
    <img src="https://cdn.rawgit.com/sindresorhus/awesome/d7305f38d29fed78fa85652e3a63e154dd8e8829/media/badge.svg" alt="Awesome">
</a>
<a href="https://doi.org/10.5194/isprs-archives-L-4-W1-2026-167-2026" target="_blank">
    <img src="https://img.shields.io/badge/DOI-10.5194%2Fisprs--archives--L--4--W1--2026--167--2026-blue.svg" alt="Published paper DOI">
</a>
<a href="https://github.com/awesome-spectral-indices/awesome-earth-observation-instruments/actions/workflows/tests.yml" target="_blank">
    <img src="https://github.com/awesome-spectral-indices/awesome-earth-observation-instruments/actions/workflows/tests.yml/badge.svg" alt="Tests">
</a>
<a href="https://github.com/sponsors/davemlz" target="_blank">
    <img src="https://img.shields.io/badge/GitHub%20Sponsors-Donate-ff69b4.svg" alt="GitHub Sponsors">
</a>
<a href="https://www.buymeacoffee.com/davemlz" target="_blank">
    <img src="https://img.shields.io/badge/Buy%20me%20a%20coffee-Donate-ff69b4.svg" alt="Buy me a coffee">
</a>
<a href="https://ko-fi.com/davemlz" target="_blank">
    <img src="https://img.shields.io/badge/kofi-Donate-ff69b4.svg" alt="Ko-fi">
</a>
<a href="https://twitter.com/dmlmont" target="_blank">
    <img src="https://img.shields.io/twitter/follow/dmlmont?style=social" alt="Twitter">
</a>
</p>

---

**GitHub**: <a href="https://github.com/awesome-spectral-indices/awesome-earth-observation-instruments" target="_blank">https://github.com/awesome-spectral-indices/awesome-earth-observation-instruments</a>

---

# Earth Observation

Earth observation (EO) instruments measure our planet from satellites, aircraft, drones, and ground systems.
They capture information about land, oceans, atmosphere, ice, and human activity, helping both experts and the public understand environmental change.

This catalogue organizes EO instrument metadata in a consistent, machine-readable format.
The goal is to make comparison, discovery, and downstream use easier for research, operations, and education.

# Schema

The core schema defines the common metadata required for every instrument, such as identifier, platform, status, operators, and reference links.
Using a single core structure improves interoperability across missions, agencies, and processing systems.

In practical terms, the core schema makes data exchange more reliable:
- developers can validate files automatically,
- analysts can query instrument metadata consistently,
- users can trace information back to references and data access links.

Additionally, we added some extensions to the core schema. They add domain-specific details without changing the core model:
- `spectral` for band and wavelength information,
- `imaging` for optical and geometric parameters,
- `radar` for active microwave instruments (SAR, altimeters, scatterometers): frequencies, polarizations, antenna, and acquisition modes,
- `data_access` for data access metadata, with access points such as Google Earth Engine and Microsoft Planetary Computer.
- `cross_links` for links to matching instrument records in external catalogues and indexes.

This modular design keeps the catalogue flexible.
Simple instruments can use only the core fields, while advanced instruments can provide richer spectral and platform access details.

See the [schema specification](SCHEMA.md) for the complete list of core and extension properties.

# Catalogue

This section organizes instruments by platform type and sensing modality to make discovery and comparison easier.
Use the table of contents below to jump directly to available categories and subcategories.

## Table of Contents
- [Satellite Instruments](#catalogue-satellite-instruments)
  - [Multispectral](#catalogue-satellite-multispectral)
  - [Hyperspectral](#catalogue-satellite-hyperspectral)
  - [Radar](#catalogue-satellite-radar)
  - [Other](#catalogue-satellite-other)
- [UAV Instruments](#catalogue-uav-instruments)
  - [Multispectral](#catalogue-uav-multispectral)
  - [RGB](#catalogue-uav-rgb)

<a id="catalogue-satellite-instruments"></a>

## Satellite Instruments

<a id="catalogue-satellite-multispectral"></a>

### Multispectral

| Id | Name | Platforms | Status | Earth Engine | Planetary Computer |
| --- | --- | --- | --- | --- | --- |
| [ASTER](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/ASTER) | Advanced Spaceborne Thermal Emission and Reflection Radiometer | Terra | **operational :white_check_mark:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/ASTER_AST_L1T_003) | [:link: link](https://planetarycomputer.microsoft.com/dataset/aster-l1t) |
| [ETM_L7](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/ETM_L7) | Enhanced Thematic Mapper Plus | Landsat 7 | **retired :no_entry:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/LANDSAT_LE07_C02_T1_L2) | [:link: link](https://planetarycomputer.microsoft.com/dataset/landsat-c2-l2) |
| [HRG_SPOT5](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/HRG_SPOT5) | High Resolution Geometric | SPOT-5 | **retired :no_entry:** |  |  |
| [HRVIR_SPOT4](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/HRVIR_SPOT4) | High Resolution Visible and Infrared | SPOT-4 | **retired :no_entry:** |  |  |
| [HRV_SPOT1](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/HRV_SPOT1) | High Resolution Visible | SPOT-1 | **retired :no_entry:** |  |  |
| [HRV_SPOT2](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/HRV_SPOT2) | High Resolution Visible | SPOT-2 | **retired :no_entry:** |  |  |
| [HRV_SPOT3](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/HRV_SPOT3) | High Resolution Visible | SPOT-3 | **retired :no_entry:** |  |  |
| [MODIS_AQUA](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/MODIS_AQUA) | Moderate Resolution Imaging Spectroradiometer | Aqua | **operational :white_check_mark:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/MODIS_061_MCD43A4) | [:link: link](https://planetarycomputer.microsoft.com/dataset/modis-43A4-061) |
| [MODIS_TERRA](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/MODIS_TERRA) | Moderate Resolution Imaging Spectroradiometer | Terra | **operational :white_check_mark:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/MODIS_061_MCD43A4) | [:link: link](https://planetarycomputer.microsoft.com/dataset/modis-43A4-061) |
| [MSI_S2A](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/MSI_S2A) | MultiSpectral Instrument | Sentinel-2A | **operational :white_check_mark:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S2_SR_HARMONIZED) | [:link: link](https://planetarycomputer.microsoft.com/dataset/sentinel-2-l2a) |
| [MSI_S2B](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/MSI_S2B) | MultiSpectral Instrument | Sentinel-2B | **operational :white_check_mark:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S2_SR_HARMONIZED) | [:link: link](https://planetarycomputer.microsoft.com/dataset/sentinel-2-l2a) |
| [MSI_S2C](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/MSI_S2C) | MultiSpectral Instrument | Sentinel-2C | **operational :white_check_mark:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S2_SR_HARMONIZED) | [:link: link](https://planetarycomputer.microsoft.com/dataset/sentinel-2-l2a) |
| [MSS_L1](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/MSS_L1) | Multispectral Scanner System | Landsat 1 | **retired :no_entry:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/LANDSAT_LM01_C02_T1) | [:link: link](https://planetarycomputer.microsoft.com/dataset/landsat-c2-l1) |
| [MSS_L2](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/MSS_L2) | Multispectral Scanner System | Landsat 2 | **retired :no_entry:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/LANDSAT_LM02_C02_T1) | [:link: link](https://planetarycomputer.microsoft.com/dataset/landsat-c2-l1) |
| [MSS_L3](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/MSS_L3) | Multispectral Scanner System | Landsat 3 | **retired :no_entry:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/LANDSAT_LM03_C02_T1) | [:link: link](https://planetarycomputer.microsoft.com/dataset/landsat-c2-l1) |
| [MSS_L4](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/MSS_L4) | Multispectral Scanner System | Landsat 4 | **retired :no_entry:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/LANDSAT_LM04_C02_T1) | [:link: link](https://planetarycomputer.microsoft.com/dataset/landsat-c2-l1) |
| [MSS_L5](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/MSS_L5) | Multispectral Scanner System | Landsat 5 | **retired :no_entry:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/LANDSAT_LM05_C02_T1) | [:link: link](https://planetarycomputer.microsoft.com/dataset/landsat-c2-l1) |
| [NAOMI_SPOT6](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/NAOMI_SPOT6) | New AstroSat Optical Modular Instrument | SPOT-6 | **operational :white_check_mark:** |  |  |
| [NAOMI_SPOT7](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/NAOMI_SPOT7) | New AstroSat Optical Modular Instrument | SPOT-7 (Azersky) | **retired :no_entry:** |  |  |
| [OLCI_S3A](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/OLCI_S3A) | Ocean and Land Colour Instrument | Sentinel-3A | **operational :white_check_mark:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S3_OLCI) | [:link: link](https://planetarycomputer.microsoft.com/dataset/sentinel-3-olci-lfr-l2-netcdf) |
| [OLCI_S3B](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/OLCI_S3B) | Ocean and Land Colour Instrument | Sentinel-3B | **operational :white_check_mark:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S3_OLCI) | [:link: link](https://planetarycomputer.microsoft.com/dataset/sentinel-3-olci-lfr-l2-netcdf) |
| [OLI2_L9](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/OLI2_L9) | Operational Land Imager 2 | Landsat 9 | **operational :white_check_mark:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/LANDSAT_LC09_C02_T1_L2) | [:link: link](https://planetarycomputer.microsoft.com/dataset/landsat-c2-l2) |
| [OLI_L8](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/OLI_L8) | Operational Land Imager | Landsat 8 | **operational :white_check_mark:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/LANDSAT_LC08_C02_T1_L2) | [:link: link](https://planetarycomputer.microsoft.com/dataset/landsat-c2-l2) |
| [PMS2_GF2](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/PMS2_GF2) | Panchromatic and Multispectral Camera 2 | Gaofen-2 | **operational :white_check_mark:** |  |  |
| [PMS_GF1](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/PMS_GF1) | Panchromatic and Multispectral Camera | Gaofen-1 | **operational :white_check_mark:** |  |  |
| [SLSTR_S3A](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/SLSTR_S3A) | Sea and Land Surface Temperature Radiometer | Sentinel-3A | **operational :white_check_mark:** |  | [:link: link](https://planetarycomputer.microsoft.com/dataset/sentinel-3-synergy-syn-l2-netcdf) |
| [SLSTR_S3B](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/SLSTR_S3B) | Sea and Land Surface Temperature Radiometer | Sentinel-3B | **operational :white_check_mark:** |  | [:link: link](https://planetarycomputer.microsoft.com/dataset/sentinel-3-synergy-syn-l2-netcdf) |
| [SPACEVIEW110_WV4](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/SPACEVIEW110_WV4) | SpaceView-110 Imaging System | WorldView-4 | **retired :no_entry:** |  |  |
| [TIRS2_L9](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/TIRS2_L9) | Thermal Infrared Sensor 2 | Landsat 9 | **operational :white_check_mark:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/LANDSAT_LC09_C02_T1_L2) | [:link: link](https://planetarycomputer.microsoft.com/dataset/landsat-c2-l2) |
| [TIRS_L8](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/TIRS_L8) | Thermal Infrared Sensor | Landsat 8 | **operational :white_check_mark:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/LANDSAT_LC08_C02_T1_L2) | [:link: link](https://planetarycomputer.microsoft.com/dataset/landsat-c2-l2) |
| [TM_L4](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/TM_L4) | Thematic Mapper | Landsat 4 | **retired :no_entry:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/LANDSAT_LT04_C02_T1_L2) | [:link: link](https://planetarycomputer.microsoft.com/dataset/landsat-c2-l2) |
| [TM_L5](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/TM_L5) | Thematic Mapper | Landsat 5 | **retired :no_entry:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/LANDSAT_LT05_C02_T1_L2) | [:link: link](https://planetarycomputer.microsoft.com/dataset/landsat-c2-l2) |
| [VGT1_SPOT4](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/VGT1_SPOT4) | Vegetation | SPOT-4 | **retired :no_entry:** |  |  |
| [VGT2_SPOT5](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/VGT2_SPOT5) | Vegetation | SPOT-5 | **retired :no_entry:** |  |  |
| [VGT3_PROBAV](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/VGT3_PROBAV) | Vegetation | PROBA-V | **retired :no_entry:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/VITO_PROBAV_C1_S1_TOC_333M) |  |
| [WFV_GF1](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/WFV_GF1) | Wide Field of View Camera | Gaofen-1 | **operational :white_check_mark:** |  |  |
| [WV110_WV2](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/WV110_WV2) | WorldView-110 Camera | WorldView-2 | **operational :white_check_mark:** |  |  |
| [WV110_WV3](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/WV110_WV3) | WorldView-110 Camera | WorldView-3 | **operational :white_check_mark:** |  |  |
| [WVL1](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/WVL1) | WorldView-Legion Camera | WorldView Legion-1 | **operational :white_check_mark:** |  |  |
| [WVL2](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/WVL2) | WorldView-Legion Camera | WorldView Legion-2 | **operational :white_check_mark:** |  |  |
| [WVL3](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/WVL3) | WorldView-Legion Camera | WorldView Legion-3 | **operational :white_check_mark:** |  |  |
| [WVL4](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/WVL4) | WorldView-Legion Camera | WorldView Legion-4 | **operational :white_check_mark:** |  |  |
| [WVL5](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/WVL5) | WorldView-Legion Camera | WorldView Legion-5 | **operational :white_check_mark:** |  |  |
| [WVL6](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/WVL6) | WorldView-Legion Camera | WorldView Legion-6 | **operational :white_check_mark:** |  |  |

<a id="catalogue-satellite-hyperspectral"></a>

### Hyperspectral

| Id | Name | Platforms | Status | Earth Engine | Planetary Computer |
| --- | --- | --- | --- | --- | --- |
| [EMIT](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/EMIT) | Earth Surface Mineral Dust Source Investigation | ISS | **operational :white_check_mark:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/NASA_EMIT_L2A_RFL) |  |
| [HSI_ENMAP](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/HSI_ENMAP) | Hyperspectral Imager | EnMAP | **operational :white_check_mark:** |  |  |
| [HYC_PRISMA](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/HYC_PRISMA) | Hyperspectral Camera | PRISMA | **operational :white_check_mark:** |  |  |

<a id="catalogue-satellite-radar"></a>

### Radar

| Id | Name | Platforms | Status | Earth Engine | Planetary Computer |
| --- | --- | --- | --- | --- | --- |
| [CSAR_S1A](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/CSAR_S1A) | C-band Synthetic Aperture Radar | Sentinel-1A | **retired :no_entry:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S1_GRD) | [:link: link](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd) |
| [CSAR_S1B](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/CSAR_S1B) | C-band Synthetic Aperture Radar | Sentinel-1B | **retired :no_entry:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S1_GRD) | [:link: link](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd) |
| [CSAR_S1C](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/CSAR_S1C) | C-band Synthetic Aperture Radar | Sentinel-1C | **operational :white_check_mark:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S1_GRD) | [:link: link](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd) |
| [CSAR_S1D](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/CSAR_S1D) | C-band Synthetic Aperture Radar | Sentinel-1D | **operational :white_check_mark:** | [:link: link](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S1_GRD) | [:link: link](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd) |

<a id="catalogue-satellite-other"></a>

### Other

| Id | Name | Platforms | Status | Earth Engine | Planetary Computer |
| --- | --- | --- | --- | --- | --- |
| [HRS_SPOT5](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/HRS_SPOT5) | High Resolution Stereoscopic | SPOT-5 | **retired :no_entry:** |  |  |
| [PAN_PRISMA](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/PAN_PRISMA) | Panchromatic Camera | PRISMA | **operational :white_check_mark:** |  |  |
| [WV60_WV1](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/WV60_WV1) | WorldView-60 Camera | WorldView-1 | **operational :white_check_mark:** |  |  |

<a id="catalogue-uav-instruments"></a>

## UAV Instruments

<a id="catalogue-uav-multispectral"></a>

### Multispectral

| Id | Name | Platforms | Status | Earth Engine | Planetary Computer |
| --- | --- | --- | --- | --- | --- |
| [ALTUMAL04_lte_MICASENSE](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/ALTUMAL04_lte_MICASENSE) | Altum AL04 (or lower) Series | UAV | **legacy :no_entry:** |  |  |
| [ALTUMAL05_MICASENSE](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/ALTUMAL05_MICASENSE) | Altum AL05 Series | UAV | **legacy :no_entry:** |  |  |
| [ALTUMAL06_gte_MICASENSE](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/ALTUMAL06_gte_MICASENSE) | Altum AL06 (or greater) Series | UAV | **legacy :no_entry:** |  |  |
| [ALTUMPT_MICASENSE](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/ALTUMPT_MICASENSE) | Altum-PT | UAV | **active :white_check_mark:** |  |  |
| [REDEDGE3_MICASENSE](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/REDEDGE3_MICASENSE) | RedEdge-3 | UAV | **legacy :no_entry:** |  |  |
| [REDEDGEMX_RX01_MICASENSE](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/REDEDGEMX_RX01_MICASENSE) | RedEdge-MX RX01 Series | UAV | **legacy :no_entry:** |  |  |
| [REDEDGEMX_RX02_gte_MICASENSE](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/REDEDGEMX_RX02_gte_MICASENSE) | RedEdge-MX RX02 (or greater) Series | UAV | **legacy :no_entry:** |  |  |
| [REDEDGEM_MICASENSE](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/REDEDGEM_MICASENSE) | RedEdge-M | UAV | **legacy :no_entry:** |  |  |
| [REDEDGEP_MICASENSE](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/REDEDGEP_MICASENSE) | RedEdge-P | UAV | **active :white_check_mark:** |  |  |
| [SEQUOIA_MULTISPECTRAL_PARROT](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/SEQUOIA_MULTISPECTRAL_PARROT) | Sequoia Multispectral Sensor | UAV | **active :white_check_mark:** |  |  |

<a id="catalogue-uav-rgb"></a>

### RGB

| Id | Name | Platforms | Status | Earth Engine | Planetary Computer |
| --- | --- | --- | --- | --- | --- |
| [SEQUOIA_RGB_PARROT](https://awesome-spectral-indices.github.io/awesome-earth-observation-instruments/instruments/SEQUOIA_RGB_PARROT) | Sequoia RGB Camera | UAV | **active :white_check_mark:** |  |  |

# Funding

The pilot of this project was funded by the Climate Change AI (CCAI)
Innovation Grants program, hosted by CCAI with the support of the Global
Methane Hub (GMH).

<p>
  <img src="docs/public/ClimateChangeAI-Logo.png" alt="Climate Change AI" height="56">
  &nbsp;&nbsp;&nbsp;
  <img src="docs/public/global-methane-hub-logo.png" alt="Global Methane Hub" height="56">
</p>

---

> [!WARNING]  
> This README.md is generated automatically from source files in `src/instruments/` via `src/code/catalogue.py` and `src/code/readme.py`. DO NOT MODIFY THIS FILE DIRECTLY.
