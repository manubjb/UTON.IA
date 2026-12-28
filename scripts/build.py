#!/usr/bin/env python3
"""Gera o zip e a versão para outras IAs de cada skill do repositório.

A partir de skill/uton-ia:
  - dist/uton-ia.zip
  - outras-ias/UTON-IA_para-outras-IAs.md

A partir de skill/harv-ia:
  - dist/harv-ia.zip
  - outras-ias/HARV-IA_para-outras-IAs.md

Para incluir outra skill, acrescente um item em SKILLS.

Uso: python3 scripts/build.py
"""
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
OTHER = ROOT / "outras-ias"

# Seções de referência, iguais em todas as skills.
REFERENCES = [
    ("REFERÊNCIA — Dificuldades → estratégias", "references/dificuldades.md"),
    ("REFERÊNCIA — Ferramentas", "references/ferramentas.md"),
    ("REFERÊNCIA — Onde colar", "references/onde-colar.md"),
    ("REFERÊNCIA — Exemplos de tom", "references/exemplos.md"),
]

# Uma configuração por skill: é só aqui que elas diferem.
SKILLS = [
    {
        "folder": "uton-ia",
        "name": "UTON.IA",
        "greeting": "Oi, UTON.IA!",
        "output": "UTON-IA_para-outras-IAs.md",
        "sections": [
            ("MODELO A — Ficha Superpoderosa", "assets/modelo-ficha.md"),
            ("MODELO B — Instruções do Projeto", "assets/modelo-instrucoes-projeto.md"),
            ("MODELO C — Manual do Laboratório", "assets/modelo-manual.md"),
            *REFERENCES,
        ],
    },
    {
        "folder": "harv-ia",
        "name": "Harv.IA",
        "greeting": "Fala, Harv!",
        "output": "HARV-IA_para-outras-IAs.md",
        "sections": [
            ("MODELO A — Ficha de Comando", "assets/modelo-ficha.md"),
            ("MODELO B — Instruções do Projeto", "assets/modelo-instrucoes-projeto.md"),
            ("MODELO C — Playbook", "assets/modelo-playbook.md"),
            *REFERENCES,
        ],
    },
]


def skill_dir(skill: dict) -> Path:
    return ROOT / "skill" / skill["folder"]


def build_zip(skill: dict) -> Path:
    DIST.mkdir(exist_ok=True)
    source = skill_dir(skill)
    out = DIST / f"{skill['folder']}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(source.rglob("*")):
            if f.is_file() and not f.name.startswith("."):
                z.write(f, Path(skill["folder"]) / f.relative_to(source))
    return out


def strip_frontmatter(text: str) -> str:
    return re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S).lstrip()


def build_other_ais(skill: dict) -> Path:
    OTHER.mkdir(exist_ok=True)
    source = skill_dir(skill)
    body = strip_frontmatter((source / "SKILL.md").read_text(encoding="utf-8"))
    # Troca as referências a arquivos pelo nome da seção correspondente neste documento.
    for title, path in skill["sections"]:
        body = body.replace(f"`{path}`", f"a seção **{title}**")
    body = body.replace("dos modelos em `assets/`", "dos modelos A, B e C, mais abaixo")

    parts = [
        f"# {skill['name']} — versão para colar em outras IAs\n",
        "Use este texto em IAs que não aceitam skills. Cole tudo como instruções "
        "(GPT personalizado, Gem, projeto) ou no começo de uma conversa nova e diga "
        f'"{skill["greeting"]}". Este arquivo é gerado a partir da pasta `skill/{skill["folder"]}`.\n',
        "---\n",
        body,
    ]
    for title, path in skill["sections"]:
        parts += ["\n---\n", f"# {title}\n", (source / path).read_text(encoding="utf-8")]

    out = OTHER / skill["output"]
    out.write_text("\n".join(parts), encoding="utf-8")
    return out


if __name__ == "__main__":
    for skill in SKILLS:
        print("ok:", build_zip(skill).relative_to(ROOT))
        print("ok:", build_other_ais(skill).relative_to(ROOT))
