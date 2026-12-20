#!/usr/bin/env python3
"""İskeleti kişiselleştirir: sistem adı, kullanıcı adı, hitap ve dil.

Yalnız standart kütüphane (Python 3.10+). Soruları sorar ya da bayrakları alır:

    python kur.py                                   # soru sorar
    python kur.py --ad Atlas --kullanici Ali --hitap hocam --dil Türkçe
    python kur.py --dry-run --ad Aksis             # hiçbir şeyi değiştirmeden gösterir

Kimlik tasarımı: sistem adı düz metin olarak aranıp değiştirilir. Kullanıcı
adı, hitap ve dil ise dosyalarda görünmez işaretlerle durur
(`<!--k:kullanici-->Ali<!--/k-->`) ve yalnız bu işaretlerin içi yeniden yazılır; düz
metinde asla aranmaz, böylece ikinci çalıştırma "Ali", "Türkçe" gibi sözcükleri başka
yerlerde bozmaz. İşaretin hemen ardındaki Türkçe ek (`'ya`, `'nın`) yeni değere göre
yeniden kurulur. Seçimler `.iskelet.json` içine yazılır. Git geçmişini ve `.git/`
klasörünü etkilemez.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STATE = ROOT / ".iskelet.json"
TEXT_SUFFIXES = {".md", ".json", ".py", ".txt", ".yml", ".yaml", ".toml", ".gitignore", ".gitkeep", ""}
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".obsidian"}
SKIP_FILES = {"kur.py", "test_kur.py", ".iskelet.json", "LICENSE"}

DEFAULTS = {"ad": "Atlas", "kullanici": "{{KULLANICI}}", "hitap": "{{HITAP}}", "dil": "{{DIL}}"}
IDENTITY_KEYS = ("kullanici", "hitap", "dil")

VOWELS = "aeıioöuü"
BACK = "aıou"
HIGH = {"a": "ı", "ı": "ı", "o": "u", "u": "u", "e": "i", "i": "i", "ö": "ü", "ü": "ü"}
VOICELESS = "çfhkpsşt"


def lower_tr(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def ek(name, kind):
    """Kesme işaretinden sonra gelen eki üretir.

    kind: dat (-(y)a/e), gen (-(n)ın/in/un/ün), acc (-(y)ı/i/u/ü), loc (-da/de/ta/te),
    abl (-dan/den/tan/ten), ins (-(y)la/le).
    """
    letters = [c for c in lower_tr(name) if c.isalpha()]
    last = letters[-1] if letters else "e"
    v = next((c for c in reversed(letters) if c in VOWELS), "e")
    vowel_final = last in VOWELS
    back = "a" if v in BACK else "e"
    high = HIGH[v]
    d = "t" if last in VOICELESS else "d"
    glide_y = "y" if vowel_final else ""
    if kind == "dat":
        return glide_y + back
    if kind == "gen":
        return ("n" if vowel_final else "") + high + "n"
    if kind == "acc":
        return glide_y + high
    if kind == "loc":
        return d + back
    if kind == "abl":
        return d + back + "n"
    if kind == "ins":
        return glide_y + "l" + back
    raise ValueError(kind)


SUFFIX_RE = r"(n?[ıiuü]n|[dt][ae]n|[dt][ae]|y?l[ae]|y?[ıiuü]|y?[ae])(?![a-zçğıöşüA-ZÇĞİÖŞÜ])"


def kind_of(sfx):
    if re.fullmatch(r"n?[ıiuü]n", sfx):
        return "gen"
    if re.fullmatch(r"[dt][ae]n", sfx):
        return "abl"
    if re.fullmatch(r"[dt][ae]", sfx):
        return "loc"
    if re.fullmatch(r"y?l[ae]", sfx):
        return "ins"
    if re.fullmatch(r"y?[ıiuü]", sfx):
        return "acc"
    return "dat"


MARK_RE = re.compile(r"<!--k:(" + "|".join(IDENTITY_KEYS) + r")-->(.*?)<!--/k-->(?:'" + SUFFIX_RE + ")?")


def is_placeholder(value):
    return value.startswith("{{")


def load_state():
    if STATE.exists():
        data = json.loads(STATE.read_text(encoding="utf-8"))
        return {**DEFAULTS, **data}
    return dict(DEFAULTS)


def is_text(path):
    if path.name in SKIP_FILES:
        return False
    return path.suffix.lower() in TEXT_SUFFIXES


def walk():
    """Kök altındaki dosya ve klasörler; sembolik bağlantılar ve kök dışına çıkanlar atlanır."""
    for dirpath, dirnames, filenames in os.walk(ROOT, followlinks=False):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS and not (Path(dirpath) / d).is_symlink())
        for name in dirnames + sorted(filenames):
            p = Path(dirpath) / name
            if p.is_symlink():
                continue
            try:
                p.resolve().relative_to(ROOT)
            except ValueError:
                continue
            yield p


def convert_text(text, old, new):
    # 1) Kimlik işaretleri: içi yeni değerle, ardındaki ek yeni değere göre yeniden yazılır
    #    ve düz metin değişimlerinden korunur.
    kept = []

    def mark(m):
        key, content, sfx = m.group(1), m.group(2), m.group(3)
        value = content if is_placeholder(new[key]) else new[key]
        out = f"<!--k:{key}-->{value}<!--/k-->"
        if sfx is not None:
            out += "'" + (sfx if is_placeholder(value) else ek(value, kind_of(sfx)))
        kept.append(out)
        return f"\x00{len(kept) - 1}\x00"

    text = MARK_RE.sub(mark, text)

    # 2) Sistem adı: `Eski'ın` ve `{{AD}}'ın` biçimindeki ekler yeni ada göre kurulur.
    names = r"(?<!\w)" + re.escape(old["ad"]) + r"|\{\{AD\}\}"
    text = re.sub("(?:" + names + ")'" + SUFFIX_RE, lambda m: new["ad"] + "'" + ek(new["ad"], kind_of(m.group(1))), text)
    text = text.replace("{{AD}}", new["ad"])
    if new["ad"] != old["ad"]:
        text = re.sub(r"(?<!\w)" + re.escape(old["ad"]) + r"(?!\w)", new["ad"].replace("\\", "\\\\"), text)

    return re.sub(r"\x00(\d+)\x00", lambda m: kept[int(m.group(1))], text)


def plan(old, new):
    """İçeriği değişecek (yol, yeni metin) çiftlerini döndürür."""
    changed = []
    for p in walk():
        if p.is_file() and is_text(p):
            try:
                text = p.read_bytes().decode("utf-8")
            except UnicodeDecodeError:
                continue
            out = convert_text(text, old, new)
            if out != text:
                changed.append((p, out))
    return changed


def ask(label, default):
    shown = default if not is_placeholder(default) else ""
    try:
        value = input(f"{label} [{shown}]: ").strip()
    except EOFError:
        value = ""
    return value or default


def main():
    ap = argparse.ArgumentParser(description="İskeleti kişiselleştir.")
    ap.add_argument("--ad", help="Sistem adı (varsayılan Atlas)")
    ap.add_argument("--kullanici", help="Senin adın")
    ap.add_argument("--hitap", help="Sana nasıl hitap edilsin")
    ap.add_argument("--dil", help="Konuşma dili (ör. Türkçe)")
    ap.add_argument("--dry-run", action="store_true", help="Değişiklikleri yazmadan göster")
    args = ap.parse_args()

    old = load_state()
    new = dict(old)
    given = {k: getattr(args, k) for k in DEFAULTS if getattr(args, k)}
    interactive = sys.stdin.isatty() and not given and not args.dry_run
    if interactive:
        new["ad"] = ask("Sistemin adı", old["ad"])
        new["kullanici"] = ask("Senin adın", old["kullanici"])
        new["hitap"] = ask("Hitap (sana nasıl seslensin)", old["hitap"])
        new["dil"] = ask("Konuşma dili", old["dil"] if not is_placeholder(old["dil"]) else "Türkçe")
    else:
        new.update(given)

    if not new["ad"].strip() or "'" in new["ad"]:
        sys.exit("Hata: --ad boş olamaz ve kesme işareti içeremez.")
    for key in IDENTITY_KEYS:
        if "<!--" in new[key] or "-->" in new[key] or "\x00" in new[key]:
            sys.exit(f"Hata: --{key} işaret karakterleri içeremez.")

    changed = plan(old, new)
    print(f"Önceki: {old}")
    print(f"Yeni:   {new}")
    print(f"İçeriği değişecek dosya: {len(changed)}")
    if args.dry_run:
        for p, _ in changed[:10]:
            print("  içerik:", p.relative_to(ROOT))
        print("--dry-run: hiçbir şey yazılmadı.")
        return

    for p, out in changed:
        p.write_bytes(out.encode("utf-8"))
    STATE.write_text(json.dumps(new, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Tamam. Seçimler .iskelet.json içine yazıldı. Sonra: python araclar/aynala.py")


if __name__ == "__main__":
    main()
