# 🏛️ Founder Board

**[🇹🇷 Türkçe](#-türkçe) · [🇬🇧 English](#-english)**

İş fikrini lansmandan önce test eden iki yapay zekâ skill'i. Two AI skills that test a business idea before you launch it.

| Skill | Ne yapar? / What it does |
|---|---|
| 🏛️ **Founder Board** | 5 kişilik yönetim kurulu fikrini puanlar, riskleri sayar ve oy verir. A five-member board scores the idea, names kill risks and votes. |
| 👥 **Consumer Panel** | 100 sanal alıcı fikrini dinler: kim alır, kim almaz, neden, hangi fiyata? 100 simulated buyers hear the pitch: who buys, who passes, why, at what price. |

**Kurul üyeleri / Board members**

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

**🏛️ Founder Board:** Fikrini, her biri farklı bir girişimci ya da yatırımcı felsefesiyle bakan beş kişilik bir kurula sunar. Her üye fikri **5 kriterde 1–10 arası** puanlar, işi öldürebilecek **3 riski** sayar, sana soracağı **tek soruyu** sorar ve **FUND (fonla) / FUND WITH CONDITIONS (şartlı fonla) / PASS (geç)** diye oy verir. Sonunda kurul başkanı oyları sabit bir kuralla sayar, kararı verir ve **14 günlük 3 somut adım** önerir.

**👥 Consumer Panel:** Hedef müşterine göre **100 farklı sanal alıcı** oluşturur (`--quick` dersen 20). Her birinin yaşı, geliri, alışkanlıkları ve itirazları farklıdır, en az %30'u doğası gereği şüphecidir. Hepsine aynı tanıtım metni gösterilir. Sonunda şunları raporlar:
- **kaç kişinin alacağı** (gerçekçi olsun diye düzeltilmiş satın alma oranıyla),
- **en çok hangi müşteri grubunun ilgilendiği**,
- **insanların neden almadığı**, kendi ağızlarından,
- **bir "hayır"ı neyin "evet"e çevireceği**,
- **kabul edilebilir fiyat aralığı** (Van Westendorp yöntemiyle).

İkisinin de amacı seni motive etmek değil, para harcamadan önce gerçeği görmeni sağlamak.

**Önerilen sıra:** önce Founder Board, sonra Consumer Panel. Panel, kurulun bulduğu en tehlikeli riskleri sanal müşterilerde test eder.

### Kurulum

Hangisini kullanıyorsan onun adımlarını takip et. Kurulum gerektirmeyen en hızlı yol **D seçeneği**.

#### A) Claude (claude.ai web, masaüstü veya mobil uygulama)
1. Zip dosyalarını indir. Açma, olduğu gibi yükleyeceksin:
   - **[founder-board.zip](https://github.com/Efermetins/founder-board/raw/main/founder-board.zip)**
   - **[consumer-panel.zip](https://github.com/Efermetins/founder-board/raw/main/consumer-panel.zip)**
2. Claude'da **Settings → Capabilities** kısmında **Code execution and file creation** (yeni arayüzde *Create and edit files*) ayarının açık olduğundan emin ol. Skill'ler bu ayar olmadan çalışmaz.
3. **Customize → Skills** sayfasına git, **"+"** butonuna, sonra **"Create skill"** ve **"Upload a skill"** seçeneklerine tıkla.
4. Zip dosyasını seç. İkinci skill için 3. ve 4. adımları tekrarla. Skill'ler listende görünecek, açık olduklarından emin ol.

#### B) Claude Code: plugin olarak (önerilen)
Claude Code içinde şu iki komutu çalıştır, iki skill birlikte kurulur:
```
/plugin marketplace add Efermetins/founder-board
/plugin install founder-board@founder-board
```
Sonra Claude Code'u yeniden başlat.

#### C) Claude Code: elle kopyalama
```bash
git clone https://github.com/Efermetins/founder-board.git
cp -r founder-board/skills/* ~/.claude/skills/
```
Sadece tek bir projede kullanmak istersen `~/.claude/skills/` yerine projenin içindeki `.claude/skills/` klasörüne kopyala.

#### D) ChatGPT, Gemini veya başka bir yapay zekâ (kurulumsuz)
1. Kullanmak istediğin prompt dosyasını aç: **[PROMPT.md](PROMPT.md)** (Founder Board) ya da **[CONSUMER_PANEL_PROMPT.md](CONSUMER_PANEL_PROMPT.md)** (Consumer Panel).
2. Sağ üstteki kopyala butonuyla (📋) içeriği kopyala, yeni bir sohbete yapıştır.
3. En alttaki köşeli parantezli kısmı silip fikrini yaz ve gönder.

### Kullanım

Kurduktan sonra ne istediğini yazman yeterli. Örnek mesajlar:

> Founder board'u çalıştır: Kadıköy'de üniversite öğrencilerine aylık abonelikle çalışma alanı kiralamak istiyorum.

> Bu fikri tüketici panelinde test et: restoranlara masada QR ile ödeme ve hesap bölüşme sistemi, aylık 1.000 TL.

> Hızlı bir panel yap (--quick), hedef müşteri İstanbul'daki kafe sahipleri.

> /founder-board veya /consumer-panel  ← Claude Code'da doğrudan komut olarak da çağırabilirsin

**Sonra şunlar olur:**
1. **Ön görüşme:** Eksik bilgileri tek mesajda sorar: ne satıyorsun, kime, kaça, hangi pazarda. Mesajında bunları zaten yazdıysan tekrar sormaz. "Sorma, direkt çalıştır" dersen eksikleri varsayım olarak işaretleyip devam eder.
2. **Değerlendirme:** Founder Board'da kurul üyeleri, Consumer Panel'de sanal alıcılar fikri ayrı ayrı değerlendirir. Claude alt ajan kullanabiliyorsa bu işler birbirinden bağımsız ajanlarda yürür.
3. **Rapor:** Puan ve oy tabloları, itirazlar, fiyat analizi ve 14 gün içinde gerçek insanlarla yapabileceğin ucuz testler.

💡 **İpucu:** Fikrini ne kadar somut anlatırsan rapor o kadar keskin olur. "Herkes için bir uygulama" yerine "İstanbul'daki 20–30 masalı restoranlar için" gibi yaz. Hangi dilde yazarsan rapor da o dilde gelir.

⚠️ **Unutma:** Sanal alıcılar da sonuçta yapay zekânın tahmini. Panel, gerçek müşterilere hangi soruları soracağını keskinleştirir ama onların yerini tutmaz.

---

## 🇬🇧 English

### What it does

**🏛️ Founder Board:** puts the idea in front of a five-member board, each member reading it through one founder or investor philosophy. Each scores it on **5 criteria, 1–10**, names the **top 3 kill risks**, asks the **one question** they'd ask in the room, and votes **FUND / FUND WITH CONDITIONS / PASS**. A chair tallies the votes with a fixed rule and lists **3 concrete actions for the next 14 days**.

**👥 Consumer Panel:** builds **100 distinct simulated buyers** from your target customer (20 with `--quick`), each with their own age, income, habits and objections, at least 30% of them skeptical by nature. All of them see the same pitch. The report shows:
- **how many would buy** (with a calibrated buy rate),
- **which segment wants it most**,
- **why people pass**, in their own words,
- **what would flip a no**,
- **the acceptable price range** (Van Westendorp).

Neither is there to cheer you on. Both are there to find the truth before you spend money.

**Suggested order:** Founder Board first, then Consumer Panel. The panel tests the board's top kill risks on simulated buyers.

### Install

Pick the one you use. The fastest, no-install route is **option D**.

#### A) Claude (claude.ai, desktop or mobile app)
1. Download the zips. Don't unzip them:
   - **[founder-board.zip](https://github.com/Efermetins/founder-board/raw/main/founder-board.zip)**
   - **[consumer-panel.zip](https://github.com/Efermetins/founder-board/raw/main/consumer-panel.zip)**
2. In Claude, make sure **Settings → Capabilities → Code execution and file creation** (*Create and edit files* in the newer layout) is on. Skills need it.
3. Go to **Customize → Skills**, click **"+"**, then **"Create skill"** and **"Upload a skill"**.
4. Select a zip. Repeat steps 3–4 for the second skill. Both appear in your skills list; make sure they're toggled on.

#### B) Claude Code — as a plugin (recommended)
Run these two commands inside Claude Code; both skills install together:
```
/plugin marketplace add Efermetins/founder-board
/plugin install founder-board@founder-board
```
Then restart Claude Code.

#### C) Claude Code — manual copy
```bash
git clone https://github.com/Efermetins/founder-board.git
cp -r founder-board/skills/* ~/.claude/skills/
```
For a single project only, copy into that project's `.claude/skills/` instead.

#### D) ChatGPT, Gemini or any other AI (no install)
1. Open the prompt you want: **[PROMPT.md](PROMPT.md)** (Founder Board) or **[CONSUMER_PANEL_PROMPT.md](CONSUMER_PANEL_PROMPT.md)** (Consumer Panel).
2. Copy it with the copy button (📋) at the top right and paste it into a new chat.
3. Replace the bracketed line at the bottom with your idea and send.

### Usage

Once installed, just say what you want. Example messages:

> Run the founder board on this: a monthly-subscription study space for university students in Kadıköy, Istanbul.

> Test this on the consumer panel: QR pay-at-table and bill-splitting for restaurants, 1,000 TL a month.

> Run a quick panel (--quick); target customer is café owners in Istanbul.

> /founder-board or /consumer-panel  ← in Claude Code you can also call them directly as commands

**What happens next:**
1. **Intake:** it asks for anything missing in one message: what you sell, to whom, at what price, in which market. It skips anything your message already answers. Say "just run it" and it fills gaps with labeled assumptions.
2. **Review:** board members (Founder Board) or simulated buyers (Consumer Panel) review the idea separately. If Claude can use sub-agents, they run in independent agents.
3. **Report:** score and vote tables, objections, price analysis, and cheap tests to run with real people in the next 14 days.

💡 **Tip:** the more specific your idea, the sharper the report. "Restaurants with 20–30 tables in Istanbul" beats "an app for everyone". The report comes back in the language you write in.

⚠️ **Remember:** simulated buyers are still an AI's guess. The panel sharpens what to ask real customers; it doesn't replace them.

---

## 📁 Files

```
founder-board/
├── README.md
├── PROMPT.md                      ← Founder Board — kopyala-yapıştır / copy-paste
├── CONSUMER_PANEL_PROMPT.md       ← Consumer Panel — kopyala-yapıştır / copy-paste
├── founder-board.zip              ← Claude'a yüklenecek / upload to Claude
├── consumer-panel.zip             ← Claude'a yüklenecek / upload to Claude
├── LICENSE
├── .claude-plugin/                ← Claude Code plugin tanımı / plugin manifest
│   ├── plugin.json
│   └── marketplace.json
└── skills/
    ├── founder-board/
    │   └── SKILL.md
    └── consumer-panel/
        ├── SKILL.md
        └── scripts/
            └── tally.py           ← sonuçları sayar / tallies the panel
```

## ⚠️ Disclaimer
Lenses are interpretations of publicly known ideas associated with these people. They are not the people themselves, and none of them is affiliated with or endorses this project. Consumer Panel buyers are simulated by AI and are not real people. This is not financial or investment advice.

Bakış açıları, bu kişilerle ilişkilendirilen ve kamuya açık fikirlerin yorumlarıdır. Bu kişilerin hiçbiri bu projeyle bağlantılı değildir ve projeyi onaylamamaktadır. Consumer Panel'deki alıcılar yapay zekâ tarafından simüle edilir, gerçek kişiler değildir. Yatırım tavsiyesi değildir.

---

Made by **Efe Ermetinler** · MIT License
