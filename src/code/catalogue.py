from __future__ import annotations

import hashlib
import json
import math
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import quote

import pandas as pd

from validators import BANDS_DIR, INSTRUMENTS_DIR, REPO_ROOT, SRF_DIR, validate_instrument

CATALOGUE_DIR = REPO_ROOT / "catalogue"
CATALOGUE_PATH = CATALOGUE_DIR / "catalogue.json"
PYPROJECT_PATH = REPO_ROOT / "pyproject.toml"
CATALOGUE_NAME = "Awesome Earth Observation Instruments"
CATALOGUE_LINK = (
    "https://github.com/awesome-spectral-indices/awesome-earth-observation-instruments/"
    "raw/refs/heads/main/catalogue/catalogue.json"
)
SRF_RAW_BASE_URL = (
    "https://raw.githubusercontent.com/"
    "awesome-spectral-indices/awesome-earth-observation-instruments/"
    "refs/heads/main/src/srf"
)


def _to_python_scalar(value: Any) -> Any:
    if hasattr(value, "item"):
        return value.item()
    return value


def _bands_csv_to_object(filename: str) -> dict[str, dict[str, Any]]:
    frame = pd.read_csv(BANDS_DIR / filename)
    output: dict[str, dict[str, Any]] = {}
    for _, row in frame.iterrows():
        band_id = str(row["band"]).strip()
        band_payload: dict[str, Any] = {}
        for col in frame.columns:
            if col == "band":
                continue
            value = row[col]
            if pd.isna(value):
                continue
            band_payload[col] = _to_python_scalar(value)
        output[band_id] = band_payload
    return output


def _bands_from_range(range_payload: dict[str, Any]) -> dict[str, dict[str, Any]]:
    minimum = float(range_payload["min"])
    maximum = float(range_payload["max"])
    if maximum <= minimum:
        raise ValueError("spectral.range.max must be greater than spectral.range.min.")

    # In both modes, min and max are the center wavelengths of the first and
    # last bands, and the default bandwidth is the spacing between centers.
    if "total_bands" in range_payload:
        total_bands = int(range_payload["total_bands"])
        if total_bands <= 0:
            raise ValueError("spectral.range.total_bands must be greater than 0.")

        if total_bands == 1:
            sampling = maximum - minimum
            center_wavelengths = [(minimum + maximum) / 2]
        else:
            sampling = (maximum - minimum) / (total_bands - 1)
            center_wavelengths = [
                minimum + idx * sampling for idx in range(total_bands)
            ]
    elif "sampling" in range_payload:
        sampling = float(range_payload["sampling"])
        if sampling <= 0:
            raise ValueError("spectral.range.sampling must be greater than 0.")

        # Retain centers up to max; max is not reached when the interval is
        # not a multiple of the sampling.
        total_bands = math.floor((maximum - minimum) / sampling + 1e-12) + 1
        center_wavelengths = [minimum + idx * sampling for idx in range(total_bands)]
    else:
        raise ValueError("spectral.range must define total_bands or sampling.")

    bandwidth = float(range_payload.get("bandwidth", sampling))
    if bandwidth <= 0:
        raise ValueError("spectral.range.bandwidth must be greater than 0.")

    bands: dict[str, dict[str, Any]] = {}
    for idx, center_wavelength in enumerate(center_wavelengths):
        band_name = f"B{idx + 1}"
        bands[band_name] = {
            "center_wavelength": center_wavelength,
            "bandwidth": bandwidth,
        }
    return bands


def _transform_spectral_inputs(instrument: dict[str, Any]) -> dict[str, Any]:
    result = json.loads(json.dumps(instrument))
    spectral = result.get("extensions", {}).get("spectral")
    if not spectral:
        return result

    bands_value = spectral.get("bands")
    if isinstance(bands_value, str):
        spectral["bands"] = _bands_csv_to_object(bands_value)
    elif "bands" not in spectral and isinstance(spectral.get("range"), dict):
        range_payload = spectral["range"]
        if (
            {"min", "max"}.issubset(range_payload)
            and ("total_bands" in range_payload or "sampling" in range_payload)
        ):
            spectral["bands"] = _bands_from_range(range_payload)

    srf_value = spectral.get("spectral_response_function")
    if isinstance(srf_value, str):
        spectral["spectral_response_function_file"] = srf_value
        # Lets clients detect when the published CSV no longer matches this
        # catalogue and cache SRFs by content instead of by version.
        spectral["spectral_response_function_sha256"] = hashlib.sha256(
            (SRF_DIR / srf_value).read_bytes()
        ).hexdigest()
        spectral["spectral_response_function"] = (
            f"{SRF_RAW_BASE_URL}/{quote(srf_value)}"
        )
    return result


def _project_version(pyproject_path: Path = PYPROJECT_PATH) -> str:
    if not pyproject_path.exists():
        raise FileNotFoundError(f"{pyproject_path.as_posix()} not found.")

    in_project = False
    for line in pyproject_path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("[") and stripped.endswith("]"):
            in_project = stripped == "[project]"
            continue
        if in_project and stripped.startswith("version"):
            _, value = stripped.split("=", 1)
            return value.strip().strip("\"'")
    raise ValueError("Could not find [project].version in pyproject.toml.")


def _platform_set(instrument: dict[str, Any]) -> set[str]:
    """Return specific platforms, ignoring generic ones such as "UAV".

    A platform named after its platform type does not identify a vehicle, so
    it cannot make two instruments companions.
    """
    platforms = instrument.get("platform", [])
    if not isinstance(platforms, list):
        platforms = [platforms] if platforms else []
    generic = str(instrument.get("platform_type", "")).lower()
    return {str(platform) for platform in platforms if str(platform).lower() != generic}


def _add_generated_relationships(instruments: dict[str, dict[str, Any]]) -> None:
    """Add catalogue-derived relationship fields to each instrument.

    ``family`` is the source value or, when absent, the acronym.
    ``family_members`` lists the other instruments of the same family, and
    ``platform_companions`` the other instruments sharing a platform.
    """

    for instrument in instruments.values():
        instrument["family"] = instrument.get("family") or instrument["acronym"]

    for instrument_id, instrument in instruments.items():
        platform = _platform_set(instrument)
        family_members: list[str] = []
        platform_companions: list[str] = []

        for other_id, other in instruments.items():
            if other_id == instrument_id:
                continue

            if other["family"] == instrument["family"]:
                family_members.append(other_id)
                continue

            if platform and platform.intersection(_platform_set(other)):
                platform_companions.append(other_id)

        instrument["family_members"] = sorted(family_members)
        instrument["platform_companions"] = sorted(platform_companions)


def _updated_timestamp(
    output_path: Path,
    version: str,
    instruments: dict[str, dict[str, Any]],
) -> str:
    """Return when the catalogue content last changed (UTC, ISO 8601).

    The previous timestamp is kept when the version and instruments are
    unchanged, so regenerating an unchanged catalogue does not modify it.
    Clients compare this value to pick the newest catalogue copy.
    """

    if output_path.exists():
        try:
            previous = json.loads(output_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            previous = {}
        if (
            previous.get("updated")
            and previous.get("version") == version
            and previous.get("instruments") == instruments
        ):
            return previous["updated"]
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def generate_catalogue(
    instruments_dir: Path = INSTRUMENTS_DIR,
    output_path: Path = CATALOGUE_PATH,
) -> dict[str, Any]:
    instruments: dict[str, dict[str, Any]] = {}
    for instrument_path in sorted(instruments_dir.glob("*.yaml")):
        validated = validate_instrument(instrument_path)
        materialized = _transform_spectral_inputs(validated)
        instruments[materialized["id"]] = materialized

    _add_generated_relationships(instruments)

    version = _project_version()
    catalogue = {
        "name": CATALOGUE_NAME,
        "version": version,
        "updated": _updated_timestamp(output_path, version, instruments),
        "link": CATALOGUE_LINK,
        "instruments": instruments,
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as handle:
        json.dump(
            catalogue,
            handle,
            ensure_ascii=False,
            allow_nan=False,
            indent=4,
        )
        handle.write("\n")
    return catalogue


if __name__ == "__main__":
    generate_catalogue()
