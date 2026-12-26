#!/usr/bin/env python3
"""Revisa las reglas del repo que se pueden comprobar sin leer: ./scripts/check_repo.py"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NO_NAVIGATION = {"USO-IA.md", "CLAUDE.md"}  # y las plantillas de starter/, que se copian al proyecto del alumno
FORBIDDEN_TEXT = {
    "voseo": r"\b(tenés|podés|querés|sabés|hacé|mirá|fijate|probá|usá|vos)\b",
    "pip": r"\bpip3? install\b|requirements\.txt",
    "npm": r"\bnpm (i|install|ci|run)\b|\bnpx\b",
    "mysql": r"\b(mysql|mariadb)\b",
    "latest": r"[:@]latest\b",
}


def main() -> int:
    errors = []
    for path in sorted(ROOT.rglob("*")):
        relative = path.relative_to(ROOT)
        if ".git" in relative.parts:
            continue
        if path.is_dir():
            if path.name == "solution":
                errors.append(f"{relative}: las soluciones no van en este repo")
        elif path.suffix == ".md":
            text = path.read_text(encoding="utf-8")
            for name, pattern in FORBIDDEN_TEXT.items():
                if re.search(pattern, text, re.IGNORECASE):
                    errors.append(f"{relative}: contiene {name}")
            needs_navigation = path.name not in NO_NAVIGATION and "starter" not in relative.parts
            if needs_navigation and "| ← Anterior | Siguiente → |" not in text[-600:]:
                errors.append(f"{relative}: falta la navegación al pie")
            # Los bloques de código contienen corchetes que no son enlaces.
            prose = re.sub(r"~~~.*?~~~".replace("~", chr(96)), "", text, flags=re.DOTALL)
            for target in re.findall(r"\]\(([^)#\s]+)", prose):
                if not re.match(r"https?:", target) and not (path.parent / target).exists():
                    errors.append(f"{relative}: enlace roto {target}")
        elif path.suffix == ".svg":
            text = path.read_text(encoding="utf-8")
            if re.search(r"Gradient|monospace", text) or "<title" not in text:
                errors.append(f"{relative}: degradado, fuente monoespaciada o falta <title>")
    print("\n".join(errors) or "Todo en orden.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
