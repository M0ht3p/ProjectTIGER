import json
from pathlib import Path
import pandas as pd

from config import BASE_DIR, GEO_ACCESSION, RESULTS_DIR


def load_pkc_probe_table(pkc_path: Path) -> pd.DataFrame:
    with pkc_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    rows = []
    for target in data.get("Targets", []):
        gene_symbol = target.get("DisplayName")
        code_class = target.get("CodeClass")
        analyte_type = target.get("AnalyteType")
        for probe in target.get("Probes", []):
            accessions = probe.get("Accession") or []
            sys_names = probe.get("SystematicName") or []
            rows.append(
                {
                    "RTS_ID": probe.get("RTS_ID"),
                    "RTS_Seq": probe.get("RTS_Seq"),
                    "ProbeID": probe.get("ProbeID"),
                    "Probe_DisplayName": probe.get("DisplayName"),
                    "Gene_Symbol": gene_symbol,
                    "CodeClass": code_class,
                    "AnalyteType": analyte_type,
                    "GenomeBuild": probe.get("GenomeBuild"),
                    "SystematicName": ";".join(str(x) for x in sys_names),
                    "Accessions": ";".join(str(x) for x in accessions),
                }
            )

    return pd.DataFrame(rows)


def choose_join_column(probes_df: pd.DataFrame, pkc_df: pd.DataFrame) -> str:
    for col in ("RTS_ID", "RTS_Seq", "ProbeID"):
        if col in probes_df.columns and col in pkc_df.columns:
            has_values = bool(pkc_df[col].notna().any())
            if has_values:
                return col
    raise ValueError(
        f"Aucune colonne clé commune trouvée (colonnes CSV : {list(probes_df.columns)})."
    )


def main() -> None:
    data_annotations_dir = BASE_DIR / "data" / "annotations"
    pkc_path = data_annotations_dir / "Hs_R_NGS_WTA_v1.0.pkc"
    input_csv = RESULTS_DIR / f"{GEO_ACCESSION}_top_probes.csv"
    output_csv = RESULTS_DIR / f"{GEO_ACCESSION}_top_probes_annotated.csv"

    if not pkc_path.exists():
        raise FileNotFoundError(f"Fichier PKC introuvable : {pkc_path}")
    if not input_csv.exists():
        raise FileNotFoundError(f"Fichier d'entrée introuvable : {input_csv}")

    probes_df = pd.read_csv(input_csv)
    pkc_df = load_pkc_probe_table(pkc_path)
    join_col = choose_join_column(probes_df, pkc_df)

    pkc_dedup = pkc_df.drop_duplicates(subset=[join_col], keep="first")

    annotated_df = probes_df.merge(pkc_dedup, on=join_col, how="left")

    unmatched = int(annotated_df["Gene_Symbol"].isna().sum())
    print(f"Clé de jointure : {join_col}")
    print(f"Lignes totales : {len(annotated_df)} | Non annotées : {unmatched}")

    output_csv.parent.mkdir(parents=True, exist_ok=True)
    annotated_df.to_csv(output_csv, index=False)
    print(f"Fichier enregistré : {output_csv}")


if __name__ == "__main__":
    main()
