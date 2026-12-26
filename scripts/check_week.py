#!/usr/bin/env python3
"""Comprueba el trabajo de una semana contra su checks.json.

Uso:
    ./scripts/check_week.py 01

Lee tu proyecto de ~/code/vision. Si lo tienes en otra ruta, defínela en la
variable de entorno APP_DIR. Solo usa la librería estándar de Python.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    if len(sys.argv) != 2:
        print("Uso: ./scripts/check_week.py NN   (ejemplo: 01)")
        return 2
    found = list((ROOT / "bootcamp").glob(f"week-{sys.argv[1]}-*/checks.json"))
    if not found:
        print(f"No hay comprobaciones para la semana {sys.argv[1]}")
        return 2
    app_dir = Path(os.environ.get("APP_DIR", "~/code/vision")).expanduser()
    if not app_dir.is_dir():
        print(f"No existe {app_dir}. Empieza por la práctica 01 o define APP_DIR.")
        return 2

    week = json.loads(found[0].read_text(encoding="utf-8"))
    print(f"Semana {week['week']} — {week['title']}  [{app_dir}]\n")
    passed = 0
    for check in week["checks"]:
        run = subprocess.run(
            ["bash", "-c", check["command"]], cwd=app_dir, capture_output=True, text=True
        )
        ok = run.returncode == 0
        passed += ok
        print(f"  {'✅' if ok else '❌'} {check['description']}")
        if not ok:
            print(f"     Revisa: {check['hint']}")
    total = len(week["checks"])
    print(f"\n{passed}/{total} comprobaciones superadas.")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
