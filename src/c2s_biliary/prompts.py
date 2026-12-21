"""Prompt format for cell type prediction.

The wording follows the C2S-Scale model card
(https://huggingface.co/vandijklab/C2S-Scale-Gemma-2-2B). The model card warns
that prompts far from the training format are not guaranteed to work, so do
not reword this.
"""

from __future__ import annotations

from typing import Sequence

ANSWER_PREFIX = "The cell type corresponding to these genes is:"


def cell_type_prompt(genes: Sequence[str], organism: str = "Homo sapiens") -> str:
    if not genes:
        raise ValueError("cannot build a prompt for a cell with no expressed genes")
    return (
        f"The following is a list of {len(genes)} gene names ordered by descending "
        f"expression level in a {organism} cell. Your task is to give the cell type "
        f"which this cell belongs to based on its gene expression.\n"
        f"Cell sentence: {' '.join(genes)}.\n"
        f"{ANSWER_PREFIX}"
    )


def clean_answer(text: str) -> str:
    """Keep the first line of the generated text, without the final period."""
    lines = text.strip().splitlines()
    first = lines[0] if lines else ""
    return first.strip().rstrip(".").strip()
