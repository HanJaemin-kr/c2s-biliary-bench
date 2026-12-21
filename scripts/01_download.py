"""Download GSE125449 from GEO and save it as one .h5ad file."""

from __future__ import annotations

import argparse
from pathlib import Path

from c2s_biliary import geo


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path("data"))
    args = parser.parse_args()

    raw_dir = args.data_dir / "gse125449_raw"
    print(f"Downloading GSE125449 into {raw_dir} ...")
    geo.download(raw_dir)

    adata = geo.load(raw_dir)
    out = args.data_dir / "gse125449.h5ad"
    adata.write_h5ad(out)

    print(f"Saved {adata.n_obs} cells x {adata.n_vars} genes to {out}")
    print()
    print(adata.obs.groupby(["cancer_type", "cell_type"], observed=True).size().unstack(fill_value=0))


if __name__ == "__main__":
    main()
