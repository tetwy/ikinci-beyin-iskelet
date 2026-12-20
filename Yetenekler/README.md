# Yetenekler (skill'ler)

Skill, bir işin nasıl yapılacağını anlatan yeniden kullanılabilir talimat paketidir. Bu klasör tek kaynaktır; hazır skill yoktur, kendinizinkileri yazarsınız.

## Yapı

```
Yetenekler/
  <skill-adi>/
    SKILL.md          # frontmatter (name, description) + talimat
    references/       # isteğe bağlı: yalnız gerektiğinde okunan ayrıntılar
```

`SKILL.md` kısa kalmalı; uzun ayrıntıyı `references/` altına koyup oradan gönderme yapın. `description` satırı skill'in ne zaman açılacağını belirler, bu yüzden somut yazın.

## Nasıl eklenir

1. `ornek-skill/` klasörünü kopyalayıp yeniden adlandırın.
2. `SKILL.md` içindeki yer tutucuları doldurun.
3. İstemcilerin okuyacağı klasörlere kopyalamak için `python araclar/aynala.py` çalıştırın.

## Aynalama

`araclar/aynala.py`, `Yetenekler/<skill>/` klasörlerini şuraya kopyalar:

- `.claude/skills/` (Claude Code)
- `.agents/skills/` (ortak istemciler)
- `.kiro/skills/` (Kiro)

Önce `python araclar/aynala.py --dry-run` ile ne yapılacağını görebilirsiniz. Aynalanan klasörler üretilmiş çıktıdır; düzenlemeyi her zaman `Yetenekler/` altında yapın.
