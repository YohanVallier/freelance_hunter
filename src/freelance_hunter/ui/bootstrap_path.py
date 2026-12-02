"""Garante que o pacote seja importável ao abrir o Streamlit pelo arquivo."""

import sys
from pathlib import Path


def ensure_src_on_path(anchor: Path) -> None:
    """Inclui o diretório `src` no path a partir de um arquivo da interface."""
    for parent in anchor.resolve().parents:
        if parent.name == "src" and (parent / "freelance_hunter").is_dir():
            text = str(parent)
            if text not in sys.path:
                sys.path.insert(0, text)
            return
    raise RuntimeError("Não encontrei a pasta src do Freelance Hunter.")
