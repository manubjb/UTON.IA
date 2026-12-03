#!/usr/bin/env python3
"""Gera dist/uton-ia.zip e outras-ias/UTON-IA_para-outras-IAs.md a partir de skill/uton-ia.

Uso: python3 scripts/build.py
"""
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skill" / "uton-ia"
DIST = ROOT / "dist"
OTHER = ROOT / "outras-ias"

SECTIONS = [
    ("MODELO A — Ficha Superpoderosa", "assets/modelo-ficha.md"),
    ("MODELO B — Instruções do Projeto", "assets/modelo-instrucoes-projeto.md"),
    ("MODELO C — Manual do Laboratório", "assets/modelo-manual.md"),
    ("REFERÊNCIA — Dificuldades → estratégias", "references/dificuldades.md"),
    ("REFERÊNCIA — Ferramentas", "references/ferramentas.md"),
    ("REFERÊNCIA — Onde colar", "references/onde-colar.md"),
    ("REFERÊNCIA — Exemplos de tom", "references/exemplos.md"),
]

PATH_TO_TITLE = {path: title for title, path in SECTIONS}


def build_zip() -> Path:
    DIST.mkdir(exist_ok=True)
    out = DIST / "uton-ia.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(SKILL.rglob("*")):
            if f.is_file() and not f.name.startswith("."):
                z.write(f, Path("uton-ia") / f.relative_to(SKILL))
    return out


def strip_frontmatter(text: str) -> str:
    return re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S).lstrip()


def build_other_ais() -> Path:
    OTHER.mkdir(exist_ok=True)
    body = strip_frontmatter((SKILL / "SKILL.md").read_text(encoding="utf-8"))
    # Troca as referências a arquivos pelo nome da seção correspondente neste documento.
    for path, title in PATH_TO_TITLE.items():
        body = body.replace(f"`{path}`", f"a seção **{title}**")
    body = body.replace("dos modelos em `assets/`", "dos modelos A, B e C, mais abaixo")

    parts = [
        "# UTON.IA — versão para colar em outras IAs\n",
        "Use este texto em IAs que não aceitam skills. Cole tudo como instruções "
        "(GPT personalizado, Gem, projeto) ou no começo de uma conversa nova e diga "
        '"Oi, UTON.IA!". Este arquivo é gerado a partir da pasta `skill/uton-ia`.\n',
        "---\n",
        body,
    ]
    for title, path in SECTIONS:
        parts += ["\n---\n", f"# {title}\n", (SKILL / path).read_text(encoding="utf-8")]

    out = OTHER / "UTON-IA_para-outras-IAs.md"
    out.write_text("\n".join(parts), encoding="utf-8")
    return out


if __name__ == "__main__":
    print("ok:", build_zip().relative_to(ROOT))
    print("ok:", build_other_ais().relative_to(ROOT))
