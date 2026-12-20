#!/usr/bin/env python3
"""Yetenekler/ altındaki skill'leri istemci klasörlerine kopyalar (aynalar).

Tek kaynak `Yetenekler/<skill>/` klasörüdür; Claude Code `.claude/skills`, ortak
istemciler `.agents/skills`, Kiro `.kiro/skills` altında arar. Yalnız standart kütüphane.

    python araclar/aynala.py            # kopyala
    python araclar/aynala.py --dry-run  # ne yapılacağını göster
"""
import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "Yetenekler"
TARGETS = [ROOT / ".claude" / "skills", ROOT / ".agents" / "skills", ROOT / ".kiro" / "skills"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    skills = sorted(d for d in SOURCE.iterdir() if (d / "SKILL.md").is_file())
    for target in TARGETS:
        for skill in skills:
            dest = target / skill.name
            print(("[dry-run] " if args.dry_run else "") + f"{skill.relative_to(ROOT)} -> {dest.relative_to(ROOT)}")
            if not args.dry_run:
                if dest.exists():
                    shutil.rmtree(dest)
                shutil.copytree(skill, dest, ignore=shutil.ignore_patterns("__pycache__"))
    print(f"{len(skills)} skill, {len(TARGETS)} hedef.")


if __name__ == "__main__":
    main()
