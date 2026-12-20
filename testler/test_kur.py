import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import kur  # noqa: E402


def new_state(**kw):
    return {**kur.DEFAULTS, **kw}


class EkTesti(unittest.TestCase):
    def test_ekler(self):
        cases = [
            ("Deneme", "dat", "ye"), ("Deneme", "gen", "nin"), ("Deneme", "acc", "yi"),
            ("Deneme", "ins", "yle"), ("Deneme", "loc", "de"), ("Deneme", "abl", "den"),
            ("Zeta", "dat", "ya"), ("Zeta", "gen", "nın"), ("Zeta", "ins", "yla"),
            ("Atlas", "dat", "a"), ("Atlas", "gen", "ın"), ("Atlas", "acc", "ı"),
            ("Atlas", "ins", "la"), ("Atlas", "loc", "ta"), ("Atlas", "abl", "tan"),
            ("Veli", "dat", "ye"), ("Ali", "gen", "nin"), ("Ali", "ins", "yle"),
            ("Okul", "gen", "un"), ("Göl", "gen", "ün"), ("Kitap", "loc", "ta"),
            ("Oku", "acc", "yu"), ("Ütü", "gen", "nün"), ("Işık", "dat", "a"),
        ]
        for name, kind, want in cases:
            with self.subTest(name=name, kind=kind):
                self.assertEqual(kur.ek(name, kind), want)


class DonusumTesti(unittest.TestCase):
    def conv(self, text, old, new):
        return kur.convert_text(text, old, new)

    def test_kullanici_eki_ve_ikinci_calisma(self):
        t = "<!--k:kullanici-->{{KULLANICI}}<!--/k-->'ya özel"
        old = new_state()
        once = self.conv(t, old, new_state(kullanici="Ali"))
        self.assertEqual(once, "<!--k:kullanici-->Ali<!--/k-->'ye özel")
        twice = self.conv(once, new_state(kullanici="Ali"), new_state(kullanici="Zeta"))
        self.assertEqual(twice, "<!--k:kullanici-->Zeta<!--/k-->'ya özel")

    def test_dil_ve_ad_duz_metinde_aranmaz(self):
        t = "Rapor biçimi (Türkçe, sıkı). Ali burada. <!--k:dil-->{{DIL}}<!--/k-->"
        old = new_state(kullanici="Ali", dil="Türkçe")
        out = self.conv(t, old, new_state(kullanici="Veli", dil="English"))
        self.assertEqual(out, "Rapor biçimi (Türkçe, sıkı). Ali burada. <!--k:dil-->English<!--/k-->")

    def test_isaret_icindeki_deger_ad_degisiminden_korunur(self):
        t = "<!--k:kullanici-->Atlas<!--/k--> ve Atlas"
        out = self.conv(t, new_state(kullanici="Atlas"), new_state(ad="Zeta", kullanici="Atlas"))
        self.assertEqual(out, "<!--k:kullanici-->Atlas<!--/k--> ve Zeta")

    def test_sistem_adi_ekleri(self):
        t = "Atlas'ın Atlas'a {{AD}}'tan Atlas'la"
        out = self.conv(t, new_state(), new_state(ad="Deneme"))
        self.assertEqual(out, "Deneme'nin Deneme'ye Deneme'den Deneme'yle")
        out2 = self.conv(out, new_state(ad="Deneme"), new_state(ad="Zeta"))
        self.assertEqual(out2, "Zeta'nın Zeta'ya Zeta'dan Zeta'yla")

    def test_kullanilmayan_deger_degismez(self):
        t = "<!--k:hitap-->{{HITAP}}<!--/k-->'a"
        self.assertEqual(self.conv(t, new_state(), new_state()), t)


if __name__ == "__main__":
    unittest.main()
