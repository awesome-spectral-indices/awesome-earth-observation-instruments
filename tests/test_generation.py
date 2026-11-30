from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
from urllib.parse import quote

import pandas as pd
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
from readme import generate_readme
from validators import (
    ValidationError,
    _validate_range,
    validate_all_instruments,
    validate_instrument,
)

BASE_INSTRUMENT = {
    "id": "TEST",
    "name": "Test Instrument",
    "acronym": "TEST",
    "type": "multispectral",
    "platform_type": "satellite",
    "platform": ["Test platform"],
    "operator": ["Test operator"],
    "contributors": ["https://github.com/davemlz"],
    "start_date": "2020-01-01",
    "status": "operational",
    "availability": "public",
    "references": ["https://example.com"],
}


def write_instrument(directory: Path, filename: str = "TEST.yaml", **changes) -> Path:
    """Write a valid test instrument with top-level changes (None removes a key)."""

    instrument = {**BASE_INSTRUMENT, **changes}
    instrument = {key: value for key, value in instrument.items() if value is not None}
    path = directory / filename
    path.write_text(yaml.safe_dump(instrument, allow_unicode=True), encoding="utf-8")
    return path


@pytest.fixture(scope="session")
def catalogue(tmp_path_factory: pytest.TempPathFactory) -> dict:
    # Generate in a temp directory so tests never rewrite repository files.
    output_path = tmp_path_factory.mktemp("generated") / "catalogue.json"
    return generate_catalogue(output_path=output_path)


def test_all_instruments_validate() -> None:
    instrument_files = sorted((REPO_ROOT / "src" / "instruments").glob("*.yaml"))

    assert len(validate_all_instruments()) == len(instrument_files)


def test_base_test_instrument_is_valid(tmp_path: Path) -> None:
    # Guards the invalid-record table below: each case changes one thing only.
    assert validate_instrument(write_instrument(tmp_path))["id"] == "TEST"


@pytest.mark.parametrize(
    ("filename", "changes"),
    [
        pytest.param("BAD-ID.yaml", {"id": "BAD-ID"}, id="id-characters"),
        pytest.param("OTHER.yaml", {}, id="id-differs-from-file-name"),
        pytest.param("TEST.yaml", {"start_date": "2020-1-5"}, id="date-format"),
        pytest.param("TEST.yaml", {"end_date": "2019-12-31"}, id="end-before-start"),
        pytest.param("TEST.yaml", {"status": "active"}, id="uav-status-on-satellite"),
        pytest.param(
            "TEST.yaml",
            {"platform_type": "uav", "status": "operational"},
            id="satellite-status-on-uav",
        ),
        pytest.param("TEST.yaml", {"contributors": None}, id="no-contributors"),
        pytest.param(
            "TEST.yaml",
            {"contributors": ["https://example.com/davemlz"]},
            id="contributor-not-github",
        ),
        pytest.param(
            "TEST.yaml",
            {
                "extensions": {
                    "data_access": {
                        "ee": {
                            "primary": {"docs": "https://x", "collection": "x"},
                            "lst": {"docs": "https://x"},
                        }
                    }
                }
            },
            id="access-role-without-collection",
        ),
        pytest.param(
            "TEST.yaml",
            {
                "extensions": {
                    "spectral": {
                        "bands": {
                            "B1": {
                                "center_wavelength": 11000,
                                "bandwidth": 1000,
                                "snr": 100,
                                "ne_delta_t": 0.3,
                            }
                        }
                    }
                }
            },
            id="snr-and-ne-delta-t",
        ),
    ],
)
def test_invalid_records_are_rejected(
    tmp_path: Path,
    filename: str,
    changes: dict,
) -> None:
    with pytest.raises(ValidationError):
        validate_instrument(write_instrument(tmp_path, filename, **changes))


@pytest.mark.parametrize(
    ("csv_row", "is_valid"),
    [
        ("B1,11000,1000,,0.3", True),
        ("B1,11000,1000,,0", False),
        ("B1,11000,1000,100,0.3", False),
    ],
)
def test_bands_csv_rows_use_the_band_schema(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    csv_row: str,
    is_valid: bool,
) -> None:
    # CSV bands are validated by our own code, not directly by jsonschema.
    monkeypatch.setattr(validators_module, "BANDS_DIR", tmp_path)
    (tmp_path / "TEST_BANDS.csv").write_text(
        f"band,center_wavelength,bandwidth,snr,ne_delta_t\n{csv_row}\n",
        encoding="utf-8",
    )
    path = write_instrument(
        tmp_path, extensions={"spectral": {"bands": "TEST_BANDS.csv"}}
    )

    if is_valid:
        validate_instrument(path)
    else:
        with pytest.raises(ValidationError):
            validate_instrument(path)


def test_catalogue_structure(catalogue: dict) -> None:
    assert list(catalogue) == ["name", "version", "updated", "link", "instruments"]
    assert catalogue["name"] == CATALOGUE_NAME
    assert catalogue["version"]
    assert catalogue["link"].endswith("/catalogue/catalogue.json")
    # Standard JSON only (no NaN or Infinity).
    json.dumps(catalogue, allow_nan=False)


def test_bands_csv_files_are_materialized(catalogue: dict) -> None:
    for instrument_path in sorted((REPO_ROOT / "src" / "instruments").glob("*.yaml")):
        source = yaml.safe_load(instrument_path.read_text(encoding="utf-8"))
        bands_file = source.get("extensions", {}).get("spectral", {}).get("bands")
        if not isinstance(bands_file, str):
            continue

        frame = pd.read_csv(REPO_ROOT / "src" / "bands" / bands_file)
        bands = catalogue["instruments"][source["id"]]["extensions"]["spectral"]["bands"]
        assert list(bands) == [str(band) for band in frame["band"]]
        for _, row in frame.iterrows():
            expected = {k: v for k, v in row.items() if k != "band" and not pd.isna(v)}
            assert bands[str(row["band"])] == expected


def test_srfs_are_linked_with_checksums(catalogue: dict) -> None:
    linked = 0
    for instrument in catalogue["instruments"].values():
        spectral = instrument.get("extensions", {}).get("spectral", {})
        filename = spectral.get("spectral_response_function_file")
        if filename is None:
            continue

        linked += 1
        assert spectral["spectral_response_function"] == (
            f"{SRF_RAW_BASE_URL}/{quote(filename)}"
        )
        assert spectral["spectral_response_function_sha256"] == hashlib.sha256(
            (REPO_ROOT / "src" / "srf" / filename).read_bytes()
        ).hexdigest()
    assert linked


def test_range_bands_are_materialized(catalogue: dict) -> None:
    spectral = catalogue["instruments"]["EMIT"]["extensions"]["spectral"]
    bands = list(spectral["bands"].values())

    assert len(bands) == spectral["range"]["total_bands"]
    assert bands[0]["center_wavelength"] == spectral["range"]["min"]
    assert bands[-1]["center_wavelength"] == spectral["range"]["max"]


@pytest.mark.parametrize(
    ("range_data", "centers", "bandwidth"),
    [
        ({"min": 400, "max": 500, "total_bands": 5}, [400, 425, 450, 475, 500], 25),
        ({"min": 400, "max": 500, "total_bands": 1}, [450], 100),
        ({"min": 400, "max": 410, "sampling": 3}, [400, 403, 406, 409], 3),
        (
            {"min": 400, "max": 500, "total_bands": 5, "bandwidth": 12},
            [400, 425, 450, 475, 500],
            12,
        ),
    ],
)
def test_bands_from_range(range_data: dict, centers: list, bandwidth: float) -> None:
    bands = _bands_from_range(range_data)

    assert list(bands) == [f"B{i + 1}" for i in range(len(centers))]
    assert [b["center_wavelength"] for b in bands.values()] == pytest.approx(centers)
    assert {b["bandwidth"] for b in bands.values()} == {bandwidth}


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
def test_invalid_range_parameters_are_rejected(range_data: dict) -> None:
    with pytest.raises(ValidationError):
        _validate_range(range_data, "TEST")


def test_readme_lists_every_instrument_under_existing_sections(
    catalogue: dict, tmp_path: Path
) -> None:
    catalogue_path = tmp_path / "catalogue.json"
    catalogue_path.write_text(json.dumps(catalogue), encoding="utf-8")
    readme = generate_readme(catalogue_path, tmp_path / "README.md")

    for instrument_id in catalogue["instruments"]:
        assert f"[{instrument_id}](" in readme
    # Every table-of-contents link points to an anchor that exists.
    for line in readme.splitlines():
        if line.lstrip().startswith("- [") and "(#catalogue-" in line:
            anchor = line.split("(#", 1)[1].rstrip(")")
            assert f'<a id="{anchor}"></a>' in readme


@pytest.mark.parametrize(
    ("srf_rows", "is_valid"),
    [
        (["400,0.1", "410,1.0"], True),
        (["400,0.1", "400,1.0"], False),
        (["410,0.1", "400,1.0"], False),
        (["400,0.1", "x,1.0"], False),
    ],
)
def test_srf_wavelengths_must_be_unique_and_increasing(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    srf_rows: list[str],
    is_valid: bool,
) -> None:
    monkeypatch.setattr(validators_module, "SRF_DIR", tmp_path)
    (tmp_path / "TEST_SRF.csv").write_text(
        "wavelength,B1\n" + "\n".join(srf_rows) + "\n", encoding="utf-8"
    )
    path = write_instrument(
        tmp_path,
        extensions={
            "spectral": {
                "bands": {"B1": {"center_wavelength": 405, "bandwidth": 10}},
                "spectral_response_function": "TEST_SRF.csv",
            }
        },
    )

    if is_valid:
        validate_instrument(path)
    else:
        with pytest.raises(ValidationError):
            validate_instrument(path)


def test_family_defaults_to_acronym_and_groups_members(catalogue: dict) -> None:
    instruments = catalogue["instruments"]

    # Explicit family groups versions with different acronyms.
    assert instruments["OLI_L8"]["family"] == instruments["OLI2_L9"]["family"] == "OLI"
    assert "OLI2_L9" in instruments["OLI_L8"]["family_members"]
    # Without an explicit family, the acronym is used.
    assert instruments["MSI_S2A"]["family"] == "MSI"
    for instrument_id, instrument in instruments.items():
        assert instrument_id not in instrument["family_members"]
        assert set(instrument["family_members"]).isdisjoint(
            instrument["platform_companions"]
        )


def test_updated_changes_only_with_content(tmp_path: Path) -> None:
    output_path = tmp_path / "catalogue.json"
    first = generate_catalogue(output_path=output_path)["updated"]
    stale = "2000-01-01T00:00:00Z"
    data = json.loads(output_path.read_text(encoding="utf-8"))
    data["updated"] = stale
    output_path.write_text(json.dumps(data), encoding="utf-8")

    # Same content keeps the stored timestamp.
    assert generate_catalogue(output_path=output_path)["updated"] == stale

    # Changed content gets a new one.
    data["instruments"]["EMIT"]["name"] = "Changed"
    output_path.write_text(json.dumps(data), encoding="utf-8")
    assert generate_catalogue(output_path=output_path)["updated"] > stale
    assert first > stale


RADAR = {
    "radar_type": "sar",
    "frequencies": {
        "C": {"center_frequency": 5.405, "band_designation": "C", "polarizations": ["VV", "VH"]}
    },
    "pulse_repetition_frequency": {"min": 1000, "max": 3000},
    "modes": {
        "IW": {
            "name": "Interferometric Wide swath",
            "polarizations": [["VV", "VH"], ["VV"]],
            "incidence_angle": {"min": 29.1, "max": 46.0},
        },
        "WV": {
            "name": "Wave",
            "incidence_angle": [{"min": 21.6, "max": 25.1}, {"min": 34.8, "max": 38.0}],
        },
    },
}


def _radar(**changes) -> dict:
    radar = json.loads(json.dumps(RADAR))
    for path, value in changes.items():
        target = radar
        *parents, key = path.split(".")
        for parent in parents:
            target = target[parent]
        target[key] = value
    return {"type": "radar", "extensions": {"radar": radar}}


def test_radar_extension_is_valid(tmp_path: Path) -> None:
    validate_instrument(write_instrument(tmp_path, **_radar()))


@pytest.mark.parametrize(
    "changes",
    [
        pytest.param(
            {"type": "multispectral", "extensions": {"radar": RADAR}}, id="non-radar-type"
        ),
        pytest.param(_radar(**{"frequencies.C.band_designation": "X"}), id="band-letter-mismatch"),
        pytest.param(_radar(**{"modes.IW.frequencies": ["L"]}), id="unknown-mode-frequency"),
        pytest.param(_radar(**{"modes.IW.polarizations": [["HH"]]}), id="undeclared-polarization"),
        pytest.param(
            _radar(**{"modes.IW.incidence_angle": {"min": 46.0, "max": 29.1}}),
            id="incidence-min-above-max",
        ),
        pytest.param(
            _radar(**{"pulse_repetition_frequency": {"min": 3000, "max": 1000}}),
            id="prf-min-above-max",
        ),
        pytest.param(_radar(**{"radar_type": "lidar"}), id="unknown-radar-type"),
    ],
)
def test_invalid_radar_extensions_are_rejected(tmp_path: Path, changes: dict) -> None:
    with pytest.raises(ValidationError):
        validate_instrument(write_instrument(tmp_path, **changes))


def test_xeo_example_matches_the_instrument_extensions() -> None:
    from vitepress import render_xeo_example

    radar = render_xeo_example({"id": "R", "extensions": {"radar": {}}})
    spectral = render_xeo_example({"id": "S", "extensions": {"spectral": {}}})
    core_only = render_xeo_example({"id": "C"})

    assert "radar_modes()" in radar and "bands()" not in radar
    assert "bands()" in spectral and "radar_modes()" not in spectral
    assert "bands()" in core_only and "radar_modes()" not in core_only
