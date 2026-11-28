# 🏛️ Founder Board

**[🇹🇷 Türkçe](#-türkçe) · [🇬🇧 English](#-english)**

Fikrini beş kişilik bir yönetim kuruluna sun. Pitch your idea to a five-member board.

| Üye / Member | Bakış açısı / Lens | Sorduğu soru / Core question |
|---|---|---|
| 💰 Offer Architect | Alex Hormozi — *$100M Offers* | Is this an offer people would feel stupid saying no to? |
| 🏰 Monopolist | Peter Thiel — *Zero to One* | Can this become a small monopoly? |
| 🍎 Product Purist | Steve Jobs — *Isaacson biography* | Would people love it, or merely use it? |
| 🚀 Startup Partner | Paul Graham — *essays* | Do people want it, and can it grow? |
| 📦 Customer Obsessive | Jeff Bezos — *shareholder letters* | Is it built backwards from the customer? |

---

## 🇹🇷 Türkçe

### Ne yapar?
Bir iş fikrini, her biri farklı bir girişimci ya da yatırımcı felsefesiyle bakan beş kişilik bir kurulun önüne koyar. Her üye:

- fikri kendi bakış açısından **5 kriterde 1–10 arası** puanlar,
- işi öldürebilecek **3 riski** sayar,
- sana sahada soracağı **tek soruyu** sorar,
- **FONLA / ŞARTLI FONLA / GEÇ** diye oy verir.

Sonunda kurul başkanı oyları sayar, net bir karar verir ve önümüzdeki **14 gün için 3 somut adım** önerir.

Amaç seni motive etmek değil. Amaç, zaman ve para harcamadan önce gerçeği görmeni sağlamak.

### Nasıl kullanılır?

**Seçenek 1: Herhangi bir yapay zekâda (en kolayı)**
1. [`PROMPT.md`](PROMPT.md) dosyasını aç ve içeriği kopyala.
2. ChatGPT, Claude, Gemini vb. bir yapay zekâda yeni bir sohbete yapıştır.
3. En alta fikrini yaz ve gönder. Türkçe yazarsan rapor da Türkçe gelir.

**Seçenek 2: Claude skill olarak**
- **Claude Code:** `founder-board` klasörünü `~/.claude/skills/` içine kopyala. Sonra "run the founder board on my idea: ..." yazman yeterli.
- **Claude uygulaması:** `founder-board` klasörünü zip'le ve Claude'a özel skill olarak yükle.

---

## 🇬🇧 English

### What it does
Puts a business idea in front of a five-member board. Each member reads it through one founder or investor philosophy and:

- scores it on **5 criteria, 1–10**,
- names the **top 3 kill risks**,
- asks the **one question** they'd ask in the room,
- votes **FUND / FUND WITH CONDITIONS / PASS**.

A chair then tallies the votes with a fixed rule, gives the verdict and lists **3 concrete actions for the next 14 days**.

It's not there to cheer you on. It's there to find the truth before you spend time and money.

### How to use

**Option 1: Any AI assistant (easiest)**
1. Open [`PROMPT.md`](PROMPT.md) and copy it.
2. Paste it into a new chat in ChatGPT, Claude, Gemini, etc.
3. Write your idea at the bottom and send.

**Option 2: As a Claude skill**
- **Claude Code:** copy the `founder-board` folder into `~/.claude/skills/`, then say "run the founder board on my idea: ...".
- **Claude app:** zip the `founder-board` folder and upload it as a custom skill.

---

## 📁 Files

```
founder-board/
├── README.md              ← bu dosya / this file
├── PROMPT.md              ← kopyala-yapıştır prompt / copy-paste prompt
├── LICENSE
└── founder-board/
    └── SKILL.md           ← Claude skill
```

## ⚠️ Disclaimer
Lenses are interpretations of publicly known ideas associated with these people. They are not the people themselves, and none of them is affiliated with or endorses this project. This is not financial or investment advice.

Bakış açıları, bu kişilerle ilişkilendirilen ve kamuya açık fikirlerin yorumlarıdır. Bu kişilerin hiçbiri bu projeyle bağlantılı değildir ve projeyi onaylamamaktadır. Yatırım tavsiyesi değildir.

---

Made by **Efe Ermetinler** · MIT License
