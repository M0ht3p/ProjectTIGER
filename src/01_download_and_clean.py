import tarfile
from config import DATA_PROCESSED_DIR, DATA_RAW_DIR, GEO_ACCESSION

def main() -> None:
    DATA_PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Accession: {GEO_ACCESSION}")

    raw_files = sorted(f for f in DATA_RAW_DIR.iterdir() if f.name != ".gitkeep")
    print("Raw files": [f.name for f in raw_files])

    for path in raw_files:
        if path.name.endswith(".tar"):
            with tarfile.open(path, "r:*") as tar:
                members = tar.getnames()
            print(f"Inside {path.name} ({len(members)} entries):", members[:15])

if __name__ == "__main__":
    main()
