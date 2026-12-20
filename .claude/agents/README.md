# Agent tanımları

Bu klasör bilerek boş. Kendi agent'larınızı buraya `<ad>.md` olarak yazarsınız; hazır agent yoktur.

Her dosya YAML frontmatter ile başlar, gövdesi agent'ın sistem talimatıdır.

```markdown
---
name: ornek-agent
description: Ne zaman çağrılacağını anlatan tek cümle.
tools: Read, Glob, Grep
model: sonnet
---
Rolün: <bir cümle>.

- Yalnız şu işi yap: <kapsam>
- Yapma: <sınır>
- Bitirmeden önce çalıştır ya da doğrula.

Rapor biçimi: <kısa, kaynaklı, sonuç önce>
```

- `name`: küçük harf, tire ile.
- `description`: ana sohbetin agent'ı ne zaman seçeceğini buradan anlar.
- `tools`: yalnız gereken araçlar; boş bırakırsanız hepsi açılır.
- `model`: iş için yeterli en hafif model.

Hangi işin hangi agent'a gideceğini `AGENTS.md` içindeki "Agent ve skill dağıtım kuralları" bölümüne yazın.
