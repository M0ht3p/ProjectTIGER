from __future__ import annotations

import re
import urllib.request
from pathlib import Path

import pandas as pd

try:
    from config import DATA_PROCESSED_DIR, GEO_ACCESSION
except ImportError:
    from src.config import DATA_PROCESSED_DIR, GEO_ACCESSION


def build_geo_gsm_url(accession: str) -> str:
    return (
        f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi"
        f"?acc={accession}&targ=gsm&form=text&view=quick"
    )


def fetch_geo_sample_titles(gsms: set[str], accession: str) -> dict[str, str]:
    url = build_geo_gsm_url(accession)
    with urllib.request.urlopen(url, timeout=30) as response:
        text = response.read().decode("utf-8", errors="replace")

    titles: dict[str, str] = {}
    current_gsm: str | None = None

    for line in text.splitlines():
        if line.startswith("^SAMPLE = "):
            current_gsm = line.split("=", 1)[1].strip()
            if current_gsm not in gsms:
                current_gsm = None
        elif current_gsm is not None and line.startswith("!Sample_title = "):
            titles[current_gsm] = line.split("=", 1)[1].strip()
            current_gsm = None

    return titles


def parse_sample_title(title: str | None) -> tuple[str, str, str, bool]:
    if not title:
        return ("unknown", "unknown", "unknown", False)
    if title == "No Template Control":
        return ("control", "ntc", "NTC", False)
    if title.startswith("MsBrain_Control"):
        return ("control", "ms_brain", "Full ROI", False)
    if title.startswith("HuPancreas_Control"):
        return ("control", "hu_pancreas", "Full ROI", False)

    match = re.match(r"^([^_]+)_ROI_(\d+)_Segment_(.+)$", title)
    if match:
        prefix, _roi, segment = match.groups()
        return ("ileum", prefix, segment, True)

    return ("other", "other", "other", False)


def main() -> None:
    processed_dir = Path(DATA_PROCESSED_DIR)
    meta_path = processed_dir / f"{GEO_ACCESSION}_sample_metadata.csv"
    out_path = processed_dir / f"{GEO_ACCESSION}_sample_metadata_geo.csv"

    meta = pd.read_csv(meta_path)
    meta["gsm"] = meta["file_name"].astype(str).str.extract(r"(GSM\d+)")

    valid_gsms = set(meta["gsm"].dropna().astype(str))
    titles = fetch_geo_sample_titles(valid_gsms, accession=GEO_ACCESSION)
    meta["sample_title"] = meta["gsm"].map(titles)

    parsed = meta["sample_title"].map(parse_sample_title)
    meta["sample_category"] = [item[0] for item in parsed]
    meta["subject_prefix"] = [item[1] for item in parsed]
    meta["segment"] = [item[2] for item in parsed]
    meta["is_ileum"] = [item[3] for item in parsed]

    # Placeholder column until SAMP vs AKR/J mapping is verified
    meta["biological_group"] = meta["subject_prefix"].where(
        meta["is_ileum"], other="control_excluded"
    )

    meta.to_csv(out_path, index=False)
    print(f"Saved enriched metadata to {out_path} ({len(meta)} rows)")


if __name__ == "__main__":
    main()
