# 🏛️ Founder Board
# 🏛️ Founder Board

**[🇹🇷 Türkçe](#-türkçe) · [🇬🇧 English](#-english)**

Fikrini beş kişilik bir yapay zekâ yönetim kuruluna sun. Pitch your idea to a five-member AI board.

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
- sana toplantıda soracağı **tek soruyu** sorar,
- **FUND (fonla) / FUND WITH CONDITIONS (şartlı fonla) / PASS (geç)** diye oy verir.

Sonunda kurul başkanı oyları sabit bir kuralla sayar, kararı verir ve önümüzdeki **14 gün için 3 somut adım** önerir.

Amaç seni motive etmek değil. Amaç, zaman ve para harcamadan önce gerçeği görmeni sağlamak.

### Kurulum

Hangisini kullanıyorsan onun adımlarını takip et. Kurulum gerektirmeyen en hızlı yol **D seçeneği**.

#### A) Claude (claude.ai web, masaüstü veya mobil uygulama)
1. **[founder-board.zip](https://github.com/Efermetins/founder-board/raw/main/founder-board.zip)** dosyasını indir. Zip'i açma, olduğu gibi yükleyeceksin.
2. Claude'da **Settings → Capabilities** kısmında **Code execution and file creation** (yeni arayüzde *Create and edit files*) ayarının açık olduğundan emin ol. Skill'ler bu ayar olmadan çalışmaz.
3. **Customize → Skills** sayfasına git, **"+"** butonuna, sonra **"Create skill"** ve **"Upload a skill"** seçeneklerine tıkla.
4. İndirdiğin `founder-board.zip` dosyasını seç. Skill listende görünecek, açık olduğundan emin ol.

#### B) Claude Code: plugin olarak (önerilen)
Claude Code içinde şu iki komutu çalıştır:
```
/plugin marketplace add Efermetins/founder-board
/plugin install founder-board@founder-board
```
Sonra Claude Code'u yeniden başlat.

#### C) Claude Code: elle kopyalama
```bash
git clone https://github.com/Efermetins/founder-board.git
cp -r founder-board/skills/founder-board ~/.claude/skills/
```
Sadece tek bir projede kullanmak istersen `~/.claude/skills/` yerine projenin içindeki `.claude/skills/` klasörüne kopyala.

#### D) ChatGPT, Gemini veya başka bir yapay zekâ (kurulumsuz)
1. **[PROMPT.md](PROMPT.md)** dosyasını aç ve sağ üstteki kopyala butonuyla (📋) içeriği kopyala.
2. Yeni bir sohbet aç ve yapıştır.
3. En alttaki `[WRITE YOUR IDEA HERE]` kısmını silip fikrini yaz ve gönder.

### Kullanım

Kurduktan sonra fikrini anlatman yeterli. Örnek mesajlar:

> Founder board'u çalıştır: Kadıköy'de üniversite öğrencilerine aylık abonelikle çalışma alanı kiralamak istiyorum.

> Bu fikri yönetim kuruluna sun: restoranlarda QR kodla masada ödeme ve hesap bölüşme uygulaması.

> /founder-board  ← Claude Code'da doğrudan komut olarak da çağırabilirsin

**Sonra şunlar olur:**
1. **Ön görüşme:** Kurul fikrini anlamak için en fazla 6 şey sorar: ne satıyorsun, kime satıyorsun, hangi sorunu çözüyorsun, nasıl para kazanıyorsun, hangi pazarda, neden sen. Mesajında bunları zaten yazdıysan tekrar sormaz. "Sorma, direkt çalıştır" dersen eksikleri varsayım olarak işaretleyip devam eder.
2. **Kurul toplantısı:** Beş üye fikri ayrı ayrı değerlendirir. Claude alt ajan kullanabiliyorsa her üye kendi ajanında, diğerlerinden bağımsız çalışır.
3. **Rapor:** Bir özet tablosu, her üyenin puan kartı, riskleri ve oyu, en sonda da kurul başkanının kararı ve 14 günlük eylem planı gelir.

💡 **İpucu:** Fikrini ne kadar somut anlatırsan rapor o kadar keskin olur. "Herkes için bir uygulama" yerine "İstanbul'daki 20–30 kişilik restoranlar için" gibi yaz. Hangi dilde yazarsan rapor da o dilde gelir.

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

### Install

Pick the one you use. The fastest, no-install route is **option D**.

#### A) Claude (claude.ai, desktop or mobile app)
1. Download **[founder-board.zip](https://github.com/Efermetins/founder-board/raw/main/founder-board.zip)**. Don't unzip it.
2. In Claude, make sure **Settings → Capabilities → Code execution and file creation** (*Create and edit files* in the newer layout) is on. Skills need it.
3. Go to **Customize → Skills**, click **"+"**, then **"Create skill"** and **"Upload a skill"**.
4. Select `founder-board.zip`. It appears in your skills list; make sure it's toggled on.

#### B) Claude Code — as a plugin (recommended)
Run these two commands inside Claude Code:
```
/plugin marketplace add Efermetins/founder-board
/plugin install founder-board@founder-board
```
Then restart Claude Code.

#### C) Claude Code — manual copy
```bash
git clone https://github.com/Efermetins/founder-board.git
cp -r founder-board/skills/founder-board ~/.claude/skills/
```
For a single project only, copy it into that project's `.claude/skills/` instead.

#### D) ChatGPT, Gemini or any other AI (no install)
1. Open **[PROMPT.md](PROMPT.md)** and copy it with the copy button (📋) at the top right.
2. Paste it into a new chat.
3. Replace `[WRITE YOUR IDEA HERE]` at the bottom with your idea and send.

### Usage

Once installed, just describe your idea. Example messages:

> Run the founder board on this: a monthly-subscription study space for university students in Kadıköy, Istanbul.

> Pitch this to the board: QR pay-at-table and bill-splitting for restaurants.

> /founder-board  ← in Claude Code you can also call it directly as a command

**What happens next:**
1. **Intake:** the board asks up to 6 things it needs: what you sell, to whom, the problem, how you make money, which market, and why you. It skips anything your message already answers. Say "just run it" and it fills gaps with labeled assumptions.
2. **Board meeting:** the five members review the idea separately. If Claude can use sub-agents, each member runs in its own agent, independent of the others.
3. **Report:** a summary table, each member's scorecard, risks and vote, then the chair's verdict and a 14-day action plan.

💡 **Tip:** the more specific your idea, the sharper the report. "Restaurants with 20–30 tables in Istanbul" beats "an app for everyone". The report comes back in the language you write in.

---

## 📁 Files

```
founder-board/
├── README.md                      ← bu dosya / this file
├── PROMPT.md                      ← kopyala-yapıştır prompt / copy-paste prompt
├── founder-board.zip              ← Claude'a yüklenecek skill / skill to upload to Claude
├── LICENSE
├── .claude-plugin/                ← Claude Code plugin tanımı / plugin manifest
│   ├── plugin.json
│   └── marketplace.json
└── skills/
    └── founder-board/
        └── SKILL.md               ← Claude skill
```

## ⚠️ Disclaimer
Lenses are interpretations of publicly known ideas associated with these people. They are not the people themselves, and none of them is affiliated with or endorses this project. This is not financial or investment advice.

Bakış açıları, bu kişilerle ilişkilendirilen ve kamuya açık fikirlerin yorumlarıdır. Bu kişilerin hiçbiri bu projeyle bağlantılı değildir ve projeyi onaylamamaktadır. Yatırım tavsiyesi değildir.

---

Made by **Efe Ermetinler** · MIT License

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
