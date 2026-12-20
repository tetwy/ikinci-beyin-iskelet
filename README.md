# Atlas · ikinci beyin iskeleti

*English summary:* an empty, customizable skeleton for a plain-Markdown "second brain" that works with AI coding assistants (Claude Code and similar). It ships a folder layout, a memory protocol (`AGENTS.md`) and a small personalization script (`kur.py`). There are no ready-made agents or skills: you write your own rules, agents and skills. Docs below are in Turkish.

Atlas, düz Markdown dosyalarından oluşan boş bir ikinci beyin iskeletidir. Hazır agent, skill ya da kural yoktur; bunları siz yazarsınız. İskelet yalnız klasör düzenini, hafıza protokolünü ve kişiselleştirme betiğini verir.

## Klasör haritası

| Yol | Ne için |
| --- | --- |
| `AGENTS.md` | Asistanın okuduğu protokol: oturum başı, hafıza, gizlilik, sizin bölümünüz |
| `CLAUDE.md` | `AGENTS.md`'yi içe alır; Claude Code'a özel boş başlıklar |
| `Hafıza/` | Core, Kurallar, Last-Session, Threads, Journal, Kararlar |
| `.claude/agents/` | Kendi agent tanımlarınız (boş; `README.md` şablon verir) |
| `Yetenekler/` | Kendi skill'leriniz (`ornek-skill/` şablon) |
| `Projeler/`, `Alanlar/`, `Görevler/`, `Kaynaklar/`, `Gelen Kutusu/` | Çalışma notları |
| `Şablonlar/` | Proje, Günlük Not, Bilgi Notu şablonları |
| `knowledge/`, `notes/`, `daily/` | Kaynaklı öğrenimler, serbest notlar, günlük kayıtlar |
| `Sistem/Klasör Rehberi.md` | Hangi not nereye gider |
| `kur.py`, `araclar/aynala.py`, `testler/` | Kişiselleştirme, skill aynalama, testler |

## Hızlı başlangıç

1. Depoyu klonlayın ya da kopyalayın (Python 3.10+ gerekir).
2. Kişiselleştirin:
   ```
   python kur.py --ad Atlas --kullanici Ali --hitap hocam --dil Türkçe
   ```
   Bayrak vermezseniz sorular sorulur. Önce `--dry-run` ile ne değişeceğini görebilirsiniz. Seçimler `.iskelet.json` içine yazılır; betik yeniden çalıştırılabilir.
3. `Hafıza/Core.md` dosyasını kendi bilgilerinizle doldurun ya da asistanın ilk oturumda sormasına izin verin.
4. Asistanı bu klasörde açın; `AGENTS.md` protokolünü okur.
5. Skill ekledikçe `python araclar/aynala.py` ile istemci klasörlerine kopyalayın.

## Kendiniz dolduracaksınız

- `AGENTS.md` içindeki "Agent ve skill dağıtım kuralları" ve "Kullanıcıya özel bölüm"
- `CLAUDE.md` içindeki dağıtım, üslup ve proje kuralı başlıkları
- `.claude/agents/` altındaki agent dosyaları
- `Yetenekler/` altındaki skill'ler
- `Hafıza/Core.md`, `Kurallar.md` ve kendi projeleriniz
- İsterseniz `.claude/settings.example.json` dosyasını `settings.json` olarak kopyalayıp izinleri ayarlayın

## Testler

```
python -m unittest discover -s testler
```

## Gizlilik uyarısı

Bu klasör kişisel notlar biriktirir. Depoyu public yapmadan önce `Hafıza/`, `Projeler/`, `notes/` ve `knowledge/` içinde kişisel bilgi, şifre, token veya özel anahtar olmadığından emin olun; gerekirse `.gitignore` içine ekleyin. `daily/` zaten git dışındadır. `visibility: private` yazmak gizleme niyetidir, şifreleme değildir.

## Lisans

MIT, bkz. `LICENSE`.
