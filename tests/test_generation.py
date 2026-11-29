from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
from urllib.parse import quote

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "src" / "code"))

import validators as validators_module
from catalogue import (
    CATALOGUE_NAME,
    SRF_RAW_BASE_URL,
    _bands_from_range,
    generate_catalogue,
)
from validators import (
    ValidationError,
    _validate_range,
    validate_all_instruments,
    validate_instrument,
)


@pytest.fixture(scope="session")
def generated_outputs(tmp_path_factory: pytest.TempPathFactory) -> dict[str, Path]:
    # Generate catalogue output in pytest's temp directory so tests never rewrite repo files.
    output_dir = tmp_path_factory.mktemp("generated")
    catalogue_path = output_dir / "catalogue.json"

    generate_catalogue(output_path=catalogue_path)

    return {
        "catalogue": catalogue_path,
    }


def test_all_instruments_validate() -> None:
    # Every YAML source file should pass schema and custom spectral validation.
    instrument_files = sorted((REPO_ROOT / "src" / "instruments").glob("*.yaml"))
    instruments = validate_all_instruments(REPO_ROOT / "src" / "instruments")

    assert len(instruments) == len(instrument_files)
    assert {instrument["id"] for instrument in instruments}
    assert all(instrument["contributors"] for instrument in instruments)


def test_slstr_records_share_bands_and_use_platform_specific_srfs() -> None:
    # SLSTR-A and SLSTR-B share nominal channels but retain measured platform SRFs.
    instruments = {
        instrument["id"]: instrument
        for instrument in validate_all_instruments(REPO_ROOT / "src" / "instruments")
    }
    slstr_a = instruments["SLSTR_S3A"]["extensions"]["spectral"]
    slstr_b = instruments["SLSTR_S3B"]["extensions"]["spectral"]

    assert slstr_a["bands"] == slstr_b["bands"] == "SLSTR_BANDS.csv"
    assert slstr_a["spectral_response_function"] == "SLSTR_S3A_SRF.csv"
    assert slstr_b["spectral_response_function"] == "SLSTR_S3B_SRF.csv"


@pytest.mark.parametrize(
    ("platform_type", "status", "is_valid"),
    [
        ("satellite", "operational", True),
        ("satellite", "active", False),
        ("airborne", "retired", True),
        ("airborne", "legacy", False),
        ("uav", "active", True),
        ("uav", "operational", False),
        ("terrestrial", "legacy", True),
        ("terrestrial", "retired", False),
        ("uav", "experimental", True),
        ("satellite", "planned", True),
    ],
)
def test_status_matches_platform_lifecycle(
    tmp_path: Path,
    platform_type: str,
    status: str,
    is_valid: bool,
) -> None:
    instrument = {
        "id": "TEST_STATUS",
        "name": "Status Test Instrument",
        "acronym": "TEST",
        "type": "other",
        "platform_type": platform_type,
        "platform": ["Test platform"],
        "operator": ["Test operator"],
        "contributors": ["https://github.com/davemlz"],
        "start_date": "2020-01-01",
        "status": status,
        "availability": "private",
        "references": ["https://example.com"],
    }
    instrument_path = tmp_path / "TEST_STATUS.yaml"
    instrument_path.write_text(yaml.safe_dump(instrument), encoding="utf-8")

    if is_valid:
        assert validate_instrument(instrument_path)["status"] == status
    else:
        with pytest.raises(ValidationError):
            validate_instrument(instrument_path)


@pytest.mark.parametrize(
    ("contributors", "is_valid"),
    [
        (["https://github.com/davemlz"], True),
        (None, False),
        ([], False),
        (["davemlz"], False),
        (["https://example.com/davemlz"], False),
        (["https://github.com/davemlz", "https://github.com/davemlz"], False),
    ],
)
def test_contributors_are_required_github_profiles(
    tmp_path: Path,
    contributors: list[str] | None,
    is_valid: bool,
) -> None:
    instrument = {
        "id": "TEST_CONTRIBUTORS",
        "name": "Contributor Test Instrument",
        "acronym": "TEST",
        "type": "other",
        "platform_type": "uav",
        "platform": ["Test platform"],
        "operator": ["Test operator"],
        "start_date": "2020-01-01",
        "status": "active",
        "availability": "private",
        "references": ["https://example.com"],
    }
    if contributors is not None:
        instrument["contributors"] = contributors

    instrument_path = tmp_path / "TEST_CONTRIBUTORS.yaml"
    instrument_path.write_text(yaml.safe_dump(instrument), encoding="utf-8")

    if is_valid:
        assert validate_instrument(instrument_path)["contributors"] == contributors
    else:
        with pytest.raises(ValidationError):
            validate_instrument(instrument_path)


@pytest.mark.parametrize(
    ("provider", "provider_metadata"),
    [
        ("ee", {}),
        (
            "planetary_computer",
            {
                "stac_endpoint": (
                    "https://planetarycomputer.microsoft.com/api/stac/v1"
                )
            },
        ),
        (
            "cdse",
            {"stac_endpoint": "https://stac.dataspace.copernicus.eu/v1"},
        ),
        (
            "eopf",
            {"stac_endpoint": "https://stac.core.eopf.eodc.eu/"},
        ),
    ],
)
def test_data_access_supports_specialized_product_roles(
    tmp_path: Path,
    provider: str,
    provider_metadata: dict[str, str],
) -> None:
    # Every provider should accept the same optional specialized product roles.
    product_roles = ("lst", "wst", "grd", "rtc", "slc")
    provider_data = {
        **provider_metadata,
        "primary": {
            "docs": "https://example.com/primary",
            "collection": "primary-collection",
        },
        **{
            role: {
                "docs": f"https://example.com/{role}",
                "collection": f"{role}-collection",
            }
            for role in product_roles
        },
    }
    instrument = {
        "id": f"TEST_{provider.upper()}",
        "name": "Data Access Test Instrument",
        "acronym": "TEST",
        "type": "other",
        "platform_type": "satellite",
        "platform": ["Test platform"],
        "operator": ["Test operator"],
        "contributors": ["https://github.com/davemlz"],
        "start_date": "2020-01-01",
        "status": "operational",
        "availability": "public",
        "extensions": {"data_access": {provider: provider_data}},
        "references": ["https://example.com"],
    }
    instrument_path = tmp_path / f"TEST_{provider.upper()}.yaml"
    instrument_path.write_text(yaml.safe_dump(instrument), encoding="utf-8")

    validated_provider = validate_instrument(instrument_path)["extensions"][
        "data_access"
    ][provider]

    assert all(role in validated_provider for role in product_roles)


@pytest.mark.parametrize("role", ["lst", "wst", "grd", "rtc", "slc"])
def test_specialized_data_access_roles_require_complete_metadata(
    tmp_path: Path,
    role: str,
) -> None:
    # Specialized roles follow the existing product shape: docs and collection.
    instrument = {
        "id": f"TEST_{role.upper()}",
        "name": "Incomplete Data Access Test Instrument",
        "acronym": "TEST",
        "type": "other",
        "platform_type": "satellite",
        "platform": ["Test platform"],
        "operator": ["Test operator"],
        "contributors": ["https://github.com/davemlz"],
        "start_date": "2020-01-01",
        "status": "operational",
        "availability": "public",
        "extensions": {
            "data_access": {
                "ee": {
                    "primary": {
                        "docs": "https://example.com/primary",
                        "collection": "primary-collection",
                    },
                    role: {"docs": f"https://example.com/{role}"},
                }
            }
        },
        "references": ["https://example.com"],
    }
    instrument_path = tmp_path / f"TEST_{role.upper()}.yaml"
    instrument_path.write_text(yaml.safe_dump(instrument), encoding="utf-8")

    with pytest.raises(ValidationError):
        validate_instrument(instrument_path)


@pytest.mark.parametrize(
    ("noise_properties", "is_valid"),
    [
        ({"ne_delta_t": 0.3}, True),
        ({"ne_delta_t": 0}, False),
        ({"ne_delta_t": -0.1}, False),
        ({"ne_delta_t": "0.3"}, False),
        ({"ne_delta_t": 0.3, "snr": 100}, False),
    ],
)
def test_inline_ne_delta_t_validation(
    tmp_path: Path,
    noise_properties: dict[str, object],
    is_valid: bool,
) -> None:
    # Thermal noise must be a positive number and cannot be combined with SNR.
    instrument = {
        "id": "TEST_INLINE_NE_DELTA_T",
        "name": "Inline Thermal Noise Test Instrument",
        "acronym": "TEST",
        "type": "multispectral",
        "platform_type": "satellite",
        "platform": ["Test platform"],
        "operator": ["Test operator"],
        "contributors": ["https://github.com/davemlz"],
        "start_date": "2020-01-01",
        "status": "operational",
        "availability": "public",
        "extensions": {
            "spectral": {
                "bands": {
                    "B1": {
                        "center_wavelength": 11000,
                        "bandwidth": 1000,
                        **noise_properties,
                    }
                }
            }
        },
        "references": ["https://example.com"],
    }
    instrument_path = tmp_path / "TEST_INLINE_NE_DELTA_T.yaml"
    instrument_path.write_text(yaml.safe_dump(instrument), encoding="utf-8")

    if is_valid:
        assert validate_instrument(instrument_path)["extensions"]["spectral"][
            "bands"
        ]["B1"]["ne_delta_t"] == 0.3
    else:
        with pytest.raises(ValidationError):
            validate_instrument(instrument_path)


@pytest.mark.parametrize(
    ("snr", "ne_delta_t", "is_valid"),
    [
        ("", "0.3", True),
        ("", "0", False),
        ("100", "0.3", False),
    ],
)
def test_bands_csv_ne_delta_t_validation(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    snr: str,
    ne_delta_t: str,
    is_valid: bool,
) -> None:
    # CSV rows must enforce the complete inline band schema, including `not`.
    monkeypatch.setattr(validators_module, "BANDS_DIR", tmp_path)
    bands_path = tmp_path / "TEST_NE_DELTA_T_BANDS.csv"
    bands_path.write_text(
        "band,center_wavelength,bandwidth,snr,ne_delta_t\n"
        f"B1,11000,1000,{snr},{ne_delta_t}\n",
        encoding="utf-8",
    )
    instrument = {
        "id": "TEST_CSV_NE_DELTA_T",
        "name": "CSV Thermal Noise Test Instrument",
        "acronym": "TEST",
        "type": "multispectral",
        "platform_type": "satellite",
        "platform": ["Test platform"],
        "operator": ["Test operator"],
        "contributors": ["https://github.com/davemlz"],
        "start_date": "2020-01-01",
        "status": "operational",
        "availability": "public",
        "extensions": {"spectral": {"bands": bands_path.name}},
        "references": ["https://example.com"],
    }
    instrument_path = tmp_path / "TEST_CSV_NE_DELTA_T.yaml"
    instrument_path.write_text(yaml.safe_dump(instrument), encoding="utf-8")

    if is_valid:
        assert validate_instrument(instrument_path)["extensions"]["spectral"][
            "bands"
        ] == bands_path.name
    else:
        with pytest.raises(ValidationError):
            validate_instrument(instrument_path)


def test_catalogue_structure_and_spectral_transforms(
    generated_outputs: dict[str, Path],
) -> None:
    # The public catalogue contract is metadata plus an instruments object.
    catalogue_text = generated_outputs["catalogue"].read_text(encoding="utf-8")
    catalogue = json.loads(
        catalogue_text,
        parse_constant=lambda value: pytest.fail(
            f"Catalogue contains non-standard JSON constant: {value}"
        ),
    )
    assert catalogue_text == json.dumps(
        catalogue,
        ensure_ascii=False,
        allow_nan=False,
        indent=4,
    ) + "\n"

    assert list(catalogue.keys()) == ["name", "version", "link", "instruments"]
    assert catalogue["name"] == CATALOGUE_NAME
    assert catalogue["version"]
    assert catalogue["link"].endswith("/catalogue/catalogue.json")
    assert isinstance(catalogue["instruments"], dict)

    instruments = catalogue["instruments"]

    # EMIT is the current real fixture for range-based hyperspectral band generation.
    assert "EMIT" in instruments
    emit_bands = instruments["EMIT"]["extensions"]["spectral"]["bands"]
    emit_range = instruments["EMIT"]["extensions"]["spectral"]["range"]
    assert len(emit_bands) == emit_range["total_bands"]
    # min and max are the first and last band centers.
    assert emit_bands["B1"]["center_wavelength"] == emit_range["min"]
    assert emit_bands[f"B{len(emit_bands)}"]["center_wavelength"] == emit_range["max"]
    assert set(emit_bands["B1"]) == {"center_wavelength", "bandwidth"}

    # Bands remain materialized, while SRFs are represented by their raw CSV URLs.
    csv_backed = [
        instrument
        for instrument in instruments.values()
        if isinstance(instrument.get("extensions", {}).get("spectral", {}).get("bands"), dict)
        and "spectral_response_function_file"
        in instrument.get("extensions", {}).get("spectral", {})
    ]
    assert csv_backed

    for instrument in csv_backed:
        spectral = instrument["extensions"]["spectral"]
        assert isinstance(spectral["bands"], dict)
        filename = spectral["spectral_response_function_file"]
        assert isinstance(filename, str)
        assert spectral["spectral_response_function"] == (
            f"{SRF_RAW_BASE_URL}/{quote(filename)}"
        )
        assert spectral["spectral_response_function_sha256"] == hashlib.sha256(
            (REPO_ROOT / "src" / "srf" / filename).read_bytes()
        ).hexdigest()

    # Generated JSON must remain standards-compliant without embedded SRF samples.
    assert "NaN" not in catalogue_text
    assert all(
        isinstance(
            instrument["extensions"]["spectral"]["spectral_response_function"],
            str,
        )
        for instrument in csv_backed
    )

    # Documented thermal noise values should be materialized without SNR.
    thermal_noise = {
        "ALTUMAL04_lte_MICASENSE": {"B6": 0.05},
        "ALTUMAL05_MICASENSE": {"B6": 0.05},
        "ALTUMAL06_gte_MICASENSE": {"B6": 0.05},
        "ALTUMPT_MICASENSE": {"B7": 0.06},
        "ASTER": {f"B{band}": 0.3 for band in range(10, 15)},
        "ETM_L7": {"B6": 0.22},
        "MODIS_TERRA": {
            "B20": 0.05,
            "B21": 0.20,
            "B22": 0.07,
            "B23": 0.07,
            "B24": 0.25,
            "B25": 0.25,
            "B27": 0.25,
            "B28": 0.25,
            "B29": 0.05,
            "B30": 0.25,
            "B31": 0.05,
            "B32": 0.05,
            "B33": 0.25,
            "B34": 0.25,
            "B35": 0.25,
            "B36": 0.35,
        },
        "MODIS_AQUA": {
            "B20": 0.05,
            "B21": 0.20,
            "B22": 0.07,
            "B23": 0.07,
            "B24": 0.25,
            "B25": 0.25,
            "B27": 0.25,
            "B28": 0.25,
            "B29": 0.05,
            "B30": 0.25,
            "B31": 0.05,
            "B32": 0.05,
            "B33": 0.25,
            "B34": 0.25,
            "B35": 0.25,
            "B36": 0.35,
        },
        "TIRS_L8": {"B10": 0.4, "B11": 0.4},
        "TIRS2_L9": {"B10": 0.4, "B11": 0.4},
        "TM_L4": {"B6": 0.5},
        "TM_L5": {"B6": 0.5},
    }
    for instrument_id, expected_bands in thermal_noise.items():
        bands = instruments[instrument_id]["extensions"]["spectral"]["bands"]
        for band_id, expected_value in expected_bands.items():
            assert bands[band_id]["ne_delta_t"] == expected_value
            assert "snr" not in bands[band_id]

    modis_b26 = instruments["MODIS_TERRA"]["extensions"]["spectral"]["bands"][
        "B26"
    ]
    assert modis_b26["snr"] == 150
    assert "ne_delta_t" not in modis_b26


def test_range_bandwidth_overrides_generated_bandwidth() -> None:
    # An explicit range bandwidth applies uniformly without changing band centers.
    total_band_range = {
        "min": 400,
        "max": 500,
        "total_bands": 4,
        "bandwidth": 12,
    }
    total_band_result = _bands_from_range(total_band_range)

    assert [band["center_wavelength"] for band in total_band_result.values()] == [
        400.0,
        pytest.approx(433.3333333),
        pytest.approx(466.6666667),
        500.0,
    ]
    assert {band["bandwidth"] for band in total_band_result.values()} == {12.0}

    sampling_range = {
        "min": 400,
        "max": 410,
        "sampling": 3,
        "bandwidth": 1.5,
    }
    sampling_result = _bands_from_range(sampling_range)

    assert [band["center_wavelength"] for band in sampling_result.values()] == [
        400.0,
        403.0,
        406.0,
        409.0,
    ]
    assert {band["bandwidth"] for band in sampling_result.values()} == {1.5}


def test_range_defaults_bandwidth_to_generation_interval() -> None:
    total_band_result = _bands_from_range(
        {"min": 400, "max": 500, "total_bands": 5}
    )
    sampling_result = _bands_from_range({"min": 400, "max": 410, "sampling": 3})

    assert {band["bandwidth"] for band in total_band_result.values()} == {25.0}
    assert {band["bandwidth"] for band in sampling_result.values()} == {3.0}


def test_sampling_range_bandwidth_is_materialized_end_to_end(tmp_path: Path) -> None:
    # Exercise schema validation and catalogue generation with a sampling-based range.
    instrument = yaml.safe_load(
        (REPO_ROOT / "src" / "instruments" / "EMIT.yaml").read_text(encoding="utf-8")
    )
    instrument["id"] = "TEST_SAMPLING_RANGE"
    instrument["extensions"]["spectral"]["range"] = {
        "min": 400,
        "max": 410,
        "sampling": 3,
        "bandwidth": 1.5,
    }

    instrument_path = tmp_path / "TEST_SAMPLING_RANGE.yaml"
    instrument_path.write_text(yaml.safe_dump(instrument), encoding="utf-8")
    catalogue = generate_catalogue(
        instruments_dir=tmp_path,
        output_path=tmp_path / "catalogue.json",
    )
    bands = catalogue["instruments"]["TEST_SAMPLING_RANGE"]["extensions"][
        "spectral"
    ]["bands"]

    assert list(bands) == ["B1", "B2", "B3", "B4"]
    assert [band["center_wavelength"] for band in bands.values()] == [
        400.0,
        403.0,
        406.0,
        409.0,
    ]
    assert {band["bandwidth"] for band in bands.values()} == {1.5}


@pytest.mark.parametrize(
    "range_data",
    [
        {"min": 400, "max": 400, "total_bands": 1},
        {"min": 400, "max": 500, "sampling": 0},
        {"min": 400, "max": 500, "total_bands": 0},
        {"min": 400, "max": 500, "sampling": 5, "bandwidth": 0},
        {"min": 400, "max": 500, "sampling": 5, "total_bands": 20},
    ],
)
def test_invalid_range_generation_parameters_are_rejected(
    range_data: dict[str, float | int],
) -> None:
    with pytest.raises(ValidationError):
        _validate_range(range_data, "TEST")


@pytest.mark.parametrize(
    ("changes", "filename"),
    [
        ({"id": "BAD-ID"}, "BAD-ID.yaml"),
        ({}, "OTHER_NAME.yaml"),
        ({"start_date": "2020-1-5"}, "TEST_CORE.yaml"),
        ({"end_date": "2019-12-31"}, "TEST_CORE.yaml"),
    ],
)
def test_invalid_core_records_are_rejected(
    tmp_path: Path,
    changes: dict[str, str],
    filename: str,
) -> None:
    # ids are used as file names, xeo attributes, and page URLs.
    instrument = {
        "id": "TEST_CORE",
        "name": "Core Test Instrument",
        "acronym": "TEST",
        "type": "other",
        "platform_type": "satellite",
        "platform": ["Test platform"],
        "operator": ["Test operator"],
        "contributors": ["https://github.com/davemlz"],
        "start_date": "2020-01-01",
        "status": "retired",
        "availability": "public",
        "references": ["https://example.com"],
        **changes,
    }
    instrument_path = tmp_path / filename
    instrument_path.write_text(yaml.safe_dump(instrument), encoding="utf-8")

    with pytest.raises(ValidationError):
        validate_instrument(instrument_path)
