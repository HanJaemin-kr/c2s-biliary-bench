"""Ask a C2S-Scale model for the cell type of every selected cell.

Answers are appended to the output CSV batch by batch. If the run stops,
start it again with the same arguments and it continues where it left off.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import anndata as ad
import pandas as pd

from c2s_biliary import model as c2s_model
from c2s_biliary.labels import GSE125449_TO_COARSE
from c2s_biliary.prompts import cell_type_prompt
from c2s_biliary.sentences import cell_sentences

COLUMNS = ["cell_id", "sample", "cancer_type", "cell_type", "n_genes_used", "answer"]


def select_cells(obs: pd.DataFrame, cancer_type: str, max_per_type: int, seed: int) -> pd.DataFrame:
    """Keep labelled cells of one cancer type, at most max_per_type per label."""
    obs = obs[obs["cell_type"].isin(GSE125449_TO_COARSE)]
    if cancer_type != "all":
        obs = obs[obs["cancer_type"] == cancer_type]
    if max_per_type > 0:
        obs = obs.groupby("cell_type", observed=True, group_keys=False).apply(
            lambda group: group.sample(n=min(len(group), max_per_type), random_state=seed)
        )
    return obs.sort_index()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path("data/gse125449.h5ad"))
    parser.add_argument("--out", type=Path, default=Path("results/predictions.csv"))
    parser.add_argument("--model", default=c2s_model.MODEL_2B)
    parser.add_argument("--quantization", choices=["none", "8bit", "4bit"], default="none")
    parser.add_argument("--cancer-type", choices=["iCCA", "HCC", "all"], default="iCCA")
    parser.add_argument("--n-genes", type=int, default=200, help="genes per cell sentence")
    parser.add_argument(
        "--max-cells-per-type",
        type=int,
        default=200,
        help="random cells kept per cell type; 0 keeps every cell",
    )
    parser.add_argument("--batch-size", type=int, default=8)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    adata = ad.read_h5ad(args.data)
    obs = select_cells(adata.obs, args.cancer_type, args.max_cells_per_type, args.seed)

    done: set[str] = set()
    if args.out.exists():
        done = set(pd.read_csv(args.out)["cell_id"])
    todo = [cell_id for cell_id in obs.index if cell_id not in done]
    print(f"{len(obs)} cells selected, {len(done)} already done, {len(todo)} to run")
    if not todo:
        return

    subset = adata[todo]
    sentences = cell_sentences(subset.X, subset.var["symbol"].tolist(), n_genes=args.n_genes)
    rows = [
        (cell_id, genes) for cell_id, genes in zip(todo, sentences) if genes
    ]  # a cell with no expressed gene cannot be asked about
    prompts = [cell_type_prompt(genes) for _, genes in rows]

    tokenizer, model = c2s_model.load_model(args.model, args.quantization)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    new_file = not args.out.exists()
    with args.out.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        if new_file:
            writer.writerow(COLUMNS)
        position = 0
        for answers in c2s_model.generate_answers(
            tokenizer, model, prompts, batch_size=args.batch_size
        ):
            for answer in answers:
                cell_id, genes = rows[position]
                meta = obs.loc[cell_id]
                writer.writerow(
                    [cell_id, meta["sample"], meta["cancer_type"], meta["cell_type"], len(genes), answer]
                )
                position += 1
            handle.flush()
            print(f"  {position}/{len(rows)}", end="\r")
    print(f"\nWrote {args.out}")


if __name__ == "__main__":
    main()
