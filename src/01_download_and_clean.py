import gzip
import io
import tarfile
import pandas as pd
from config import DATA_PROCESSED_DIR, DATA_RAW_DIR, GEO_ACCESSION


def extract_section_lines(lines: list[str], tag: str) -> list[str]:
    open_tag = f"<{tag}>"
    close_tag = f"</{tag}>"
    in_section = False
    captured = []

    for raw_line in lines:
        line = raw_line.strip()
        if line == open_tag:
            in_section = True
            continue
        if line == close_tag:
            break
        if in_section and line:
            captured.append(line)

    return captured


def parse_dcc_file(gz_path) -> tuple[dict[str, str], pd.Series]:
    with gzip.open(gz_path, "rt", encoding="utf-8", errors="replace") as handle:
        lines = handle.read().splitlines()

    meta = {"file_name": gz_path.name}
    for section in ("Scan_Attributes", "NGS_Processing_Attributes"):
        for entry in extract_section_lines(lines, section):
            parts = entry.split(",", 1)
            if len(parts) == 2:
                meta[parts[0].strip()] = parts[1].strip().strip('"')

    code_lines = extract_section_lines(lines, "Code_Summary")
    df = pd.read_csv(
        io.StringIO("\n".join(code_lines)),
        header=None,
        names=["RTS_ID", "Count"],
    )
    df["Count"] = pd.to_numeric(df["Count"], errors="coerce").fillna(0)
    sample_id = meta.get("ID", gz_path.name.split("_")[0])
    counts = df.groupby("RTS_ID", as_index=True)["Count"].sum()
    counts.name = sample_id
    return meta, counts


def main() -> None:
    extract_dir = DATA_PROCESSED_DIR / f"{GEO_ACCESSION}_extracted"
    extract_dir.mkdir(parents=True, exist_ok=True)

    tar_path = DATA_RAW_DIR / f"{GEO_ACCESSION}_RAW.tar"
    with tarfile.open(tar_path, "r:*") as tar:
        tar.extractall(path=extract_dir)

    dcc_files = sorted(extract_dir.rglob("*.dcc.gz"))
    print(f"Found {len(dcc_files)} .dcc.gz files")

    all_meta = []
    all_counts = []
    for gz_path in dcc_files:
        meta, counts = parse_dcc_file(gz_path)
        all_meta.append(meta)
        all_counts.append(counts)

    meta_df = pd.DataFrame(all_meta)
    counts_df = pd.concat(all_counts, axis=1).fillna(0)

    meta_out = DATA_PROCESSED_DIR / f"{GEO_ACCESSION}_sample_metadata.csv"
    counts_out = DATA_PROCESSED_DIR / f"{GEO_ACCESSION}_raw_counts.csv"
    meta_df.to_csv(meta_out, index=False)
    counts_df.to_csv(counts_out)

    print("Saved metadata:", meta_out, meta_df.shape)
    print("Saved count matrix:", counts_out, counts_df.shape)
    print(counts_df.head())

if __name__ == "__main__":
    main()
