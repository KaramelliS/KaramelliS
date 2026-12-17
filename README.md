<!--fig-header-->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img alt="Mustafa Berkay Yalçın (Berkay), @KaramelliS. 18, Tokat, Türkiye. I'd rather speak the protocol than drive a browser. A pixel-art landscape of pines, a cabin and a streetlight." src="assets/header-light.svg" width="100%">
</picture>
<!--/fig-header-->

## The habit

Headless Chrome is roughly 300 MB of dependency to press a button that is really
one HTTP request. So I read the traffic instead, work out what the server
actually wants, and send that.

The result is smaller, it is faster, and it does not break when somebody renames
a CSS class. It is why `aterkeep` fits in a 2.3 MB binary with no runtime under
it, and why `shortlink-bypass` resolves a gateway in milliseconds where a browser
needs seconds.

I'm Mustafa Berkay Yalçın (just Berkay is fine), 18, from Tokat, Türkiye. I write Rust, Node.js and Python, and I pick whichever
one the problem is asking for: a background daemon gets Rust, an edge API gets
JavaScript, anything with data in it gets Python.

<!--fig-fields-->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/fields-dark.svg">
  <img alt="Activity: contributions, commits, repositories and best day." src="assets/fields-light.svg" width="100%">
</picture>
<!--/fig-fields-->

<!--fig-calendar-->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/calendar-dark.svg">
  <img alt="Contribution calendar since the account opened, with the weeks before it folded into one band." src="assets/calendar-light.svg" width="100%">
</picture>
<!--/fig-calendar-->

## Things I've built

<!--projects-->
<table>
<tr>
<td width="50%" valign="top">

#### [aterkeep](https://github.com/KaramelliS/aterkeep)
<sub>`Rust` · `axum` · `tokio` — 45 stars</sub>

A self-hosted manager that keeps a free Aternos Minecraft
server online around the clock. One ~2.3 MB binary: keep-alive
loop, embedded web panel in **14 languages**, live console,
anti-idle Minecraft bot, AES-256-GCM encrypted session.

**Hardest part:** the queue. Aternos opens a ~30 second window
when your turn comes and sends you to the back if nobody
answers, which is why plain keep-alive scripts wait forever.
This one answers it.

Pure HTTP. No Selenium, no Puppeteer, no browser.

<sub>0x00 · 09 Aug 2026 → 29 Oct 2026</sub>

</td>
<td width="50%" valign="top">

#### [shortlink-bypass](https://github.com/KaramelliS/shortlink-bypass)
<sub>`Python` · `curl` — 7 stars — MIT</sub>

Resolves link-gateway services — linkvertise, adf.ly, cpmlink,
boost.ink, aylink — straight to the destination.
**1240+ validated redirect followers.**

Each gateway is a reverse-engineered redirect chain rather than
a rendered page, so it finishes in milliseconds where a headless
browser needs seconds.

Packaged with `pyproject.toml`, a one-line `install.sh` and CI.
Dead services get retired to `shorteners_inactive.txt` instead
of failing silently.

<sub>0x01 · 30 Jun 2026 → 19 Aug 2026</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### [cloudflare-temp-sms](https://github.com/KaramelliS/cloudflare-temp-sms)
<sub>`Node.js` · `Fastify` · `Redis` — MIT</sub>

Turns **Cloudflare Email Routing** into a zero-config disposable
**temp-mail API**. Create an inbox, receive mail by webhook,
everything expires on a Redis TTL.

Rate limiting and CORS are built in rather than bolted on, and
it ships with Docker, Railway and Render configs, so deploying
it is one command wherever you like.

<sub>0x02 · 20 Jul 2026 → 19 Aug 2026</sub>

</td>
<td width="50%" valign="top">

#### [comic-translator](https://github.com/KaramelliS/comic-translator)
<sub>`Python` · `OpenCV` · `EasyOCR` · `Streamlit`</sub>

A full comic and manga translation pipeline: **speech-bubble
detection, OCR, translation, then re-rendering** the new text
back into the original bubble, with a Streamlit UI on top.

The interesting problem is not the translating. It is putting
the text back so the page still looks drawn rather than
pasted.

<sub>0x03 · 30 Jun 2026 → 19 Aug 2026</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### [valorant-fandom](https://github.com/KaramelliS/valorant-fandom)
<sub>`HTML` · `Python` · `JavaScript`</sub>

Valorant wiki data as a **serverless JS library** — agents,
weapons, maps, ranks and skins across 5 modules, served straight
from GitHub raw URLs.

Scraped once with Python, shipped as static JSON. No API key, no
backend, no rate limit.

<sub>0x04 · 10 Jul 2026 → 19 Aug 2026</sub>

</td>
<td width="50%" valign="top">

#### [agent-setup](https://github.com/KaramelliS/agent-setup)
<sub>`docs`</sub>

Cross-OS setup memory for coding agents — OpenCode, Claude Code
and Codex — so a Windows, Linux and macOS machine can each log
what they configured and stay in sync.

Notes rather than a program, but it saves an afternoon every
time a new box gets set up.

<sub>0x05 · 19 Jul 2026 → 19 Aug 2026</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### [chromium-oscrypt-notes](https://github.com/KaramelliS/chromium-oscrypt-notes)
<sub>`Python` · `abe` · `app-bound-encryption` · `chrome`</sub>

Format documentation: Chromium OSCrypt, App-Bound Encryption (v20), and why 'extract from any machine' died in 2024. TR + EN.

<sub>0x06 · 25 Nov 2026 → 25 Nov 2026</sub>

</td>
<td width="50%" valign="top">

#### [qwen2api](https://github.com/KaramelliS/qwen2api)
<sub>`JavaScript`</sub>

_No description yet._

<sub>0x07 · 16 Nov 2026 → 16 Nov 2026</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### [uwu-assets](https://github.com/KaramelliS/uwu-assets)
<sub></sub>

build artifacts

<sub>0x08 · 10 Nov 2026 → 15 Nov 2026</sub>

</td>
<td width="50%" valign="top">

#### [claude-custom-models](https://github.com/KaramelliS/claude-custom-models)
<sub>`JavaScript` · `claude` · `claude-desktop` · `deepseek` — 1 star — MIT</sub>

Run any LLM (DeepSeek, Qwen, GPT, local models) inside Claude Desktop — local patcher + Anthropic↔OpenAI translation proxy

<sub>0x09 · 04 Oct 2026 → 04 Oct 2026</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### [kaesra](https://github.com/KaramelliS/kaesra)
<sub>`PHP`</sub>

Kaesra — Counter-Strike 1.6 icin rank ve istatistik sistemi. ReAPI + PHP, MOTD sunumu, tema sistemi. CC BY-NC-SA 4.0.

<sub>0x0A · 03 Oct 2026 → 03 Oct 2026</sub>

</td>
<td width="50%" valign="top">

#### [svgforge](https://github.com/KaramelliS/svgforge)
<sub>`TypeScript`</sub>

Generate GitHub README SVGs locally. 32 card types, 22 themes. Clone and build — npm publish is planned, not live yet.

<sub>0x0B · 29 Sep 2026 → 29 Sep 2026</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### [netportal](https://github.com/KaramelliS/netportal)
<sub>`HTML`</sub>

Sıradan bir kayıt formu. Telefon numaranızı girmeyi deneyin.

<sub>0x0C · 07 Sep 2026 → 07 Sep 2026</sub>

</td>
<td width="50%" valign="top">

#### [astor-web](https://github.com/KaramelliS/astor-web)
<sub>`TypeScript`</sub>

Astor Enerji kurumsal web sitesi — Next 16 statik export, GitHub Pages

<sub>0x0D · 03 Sep 2026 → 03 Sep 2026</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### [claude-desktop-glm](https://github.com/KaramelliS/claude-desktop-glm)
<sub>`PowerShell`</sub>

Point the Claude Desktop app at GLM 5.3 or any Anthropic-compatible gateway, from PowerShell

<sub>0x0E · 01 Sep 2026 → 01 Sep 2026</sub>

</td>
<td width="50%" valign="top">

#### [nimbus-cloud-gaming](https://github.com/KaramelliS/nimbus-cloud-gaming)
<sub>`HTML`</sub>

NIMBUS — cloud gaming concept site for KodYazar Codejam 2026

<sub>0x0F · 30 Aug 2026 → 30 Aug 2026</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### [kablo](https://github.com/KaramelliS/kablo)
<sub>`Kotlin`</sub>

Run Claude Code on your desktop from your phone. QR pairing, free Cloudflare tunnel, no server.

<sub>0x10 · 22 Aug 2026 → 22 Aug 2026</sub>

</td>
<td width="50%" valign="top">

#### [curfew](https://github.com/KaramelliS/curfew)
<sub>`Rust` · `automation` · `claude` · `claude-code` — MIT</sub>

Run Claude Code until a wall-clock deadline, then stop.

<sub>0x11 · 20 Aug 2026 → 20 Aug 2026</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### [reread](https://github.com/KaramelliS/reread)
<sub>`Rust` · `claude` · `claude-code` · `cli` — MIT</sub>

Where Claude Code tokens actually go: 96% of them are re-reads.

<sub>0x12 · 20 Aug 2026 → 20 Aug 2026</sub>

</td>
<td width="50%" valign="top">

#### [auto-ominous](https://github.com/KaramelliS/auto-ominous)
<sub>`Java` · `fabric` · `fabricmc` · `minecraft` — 1 star — MIT</sub>

One key drinks an Ominous Bottle from anywhere in your inventory and puts your hotbar back. Fabric, Minecraft 1.21.1 to 1.21.11.

<sub>0x13 · 11 Aug 2026 → 19 Aug 2026</sub>

</td>
</tr>
</table>
<!--/projects-->

<!--fig-segments-->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/segments-dark.svg">
  <img alt="Every public project on one timeline, from the day its repository was created to its last push." src="assets/segments-light.svg" width="100%">
</picture>
<!--/fig-segments-->

<!--fig-langs-->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/langs-dark.svg">
  <img alt="Languages by bytes of source GitHub reports for each one." src="assets/langs-light.svg" width="100%">
</picture>
<!--/fig-langs-->

## What this page is not telling you

Every profile shows its wins. Here is the other column, because a page without one
is a sales pitch.

- **The account is young.** It opened in June 2026. The contribution wall above is
  mostly empty for a reason, and the figure marks exactly where it stops being
  empty rather than cropping the year to look busier.
- **Stars are not users.** Nearly all of mine are on one repository. Across every
  project there is a single fork and not one issue, which is what it looks like
  when people like the README and never run the thing. I have not done the work
  of getting any of this in front of someone who would.
- **The language split is lopsided.** Look at the language chart above: Python is most of my
  public source and Rust is most of the rest. I describe myself as writing three
  languages; the bytes describe someone who reaches for Python first.
- **Test coverage is thin.** `shortlink-bypass` has CI and a validated gateway
  list. Most of the rest is verified by running it, which is not the same thing.
- **Some repositories are dumps, not products.** `valorant-fandom` is scraped
  JSON. It is on the profile because it is real, not because it is finished.

## Now

- Building **rovecode** — a coding agent for the terminal (AGPL-3.0, Bun +
  TypeScript) and the model platform behind it — under
  [RoveCode Lab](https://github.com/RoveCode-Lab): one OpenAI-compatible API,
  every model. The org is the project's home; the project itself — code, name,
  domains, infrastructure — is mine, and it leaves with me if I ever do. That is
  not a mood, it is written down:
  [GOVERNANCE.md](https://github.com/RoveCode-Lab/rovecode/blob/main/GOVERNANCE.md).
- Turning **aterkeep** into something a stranger can install: 14 languages,
  installers for three platforms, a design system, a promo video per language.
- Reading a lot of **Go**. Nothing public in it yet, so it is not in the list
  above — it goes there the day there is a repository to point at.
- Whatever catches my attention next. I'm 18 and I would rather stay curious than
  specialise early.

## How this page is built

Every figure above is drawn by [`scripts/build.py`](scripts/build.py) from the
GitHub GraphQL API, on a schedule and on every push
[in Actions](.github/workflows/refresh.yml). No badge service, nothing hand-typed,
no number that can quietly go stale.

The header is pixel art drawn by
[`scripts/pixelscene.py`](scripts/pixelscene.py): snow on the far mountains, a
pine forest, a pond and a meadow, painted on a 150×50 grid. The name is set in a
5×7 pixel font drawn as rects, because no webfont survives GitHub's SVG
sanitiser.

Each figure is written twice, once per theme, and paired in a `<picture>`, so a
reader on GitHub's light theme is not handed a black slab.

<details>
<summary><b>Türkçe</b></summary>

<br/>

Merhaba, ben **Mustafa Berkay Yalçın**, kısaca Berkay. 18 yaşındayım, **Tokat**'ta yaşıyorum. **Rust, Node.js ve
Python** yazıyorum ve problem hangisini istiyorsa onu kullanıyorum.

Yaptığım işlerin çoğunda ortak bir alışkanlık var: **tarayıcı sürmektense
protokolü kendim konuşmayı tercih ediyorum.** Aslında tek bir HTTP isteğinden
ibaret olan bir düğmeye basmak için 300 MB'lık headless Chrome taşımanın anlamı
yok. Trafiği okuyup sunucunun gerçekte ne istediğini çıkarıyorum ve onu
gönderiyorum. Sonuç daha küçük, daha hızlı oluyor ve biri bir CSS sınıfının adını
değiştirdiğinde bozulmuyor.

`aterkeep`'in hiçbir runtime'a ihtiyaç duymadan 2.3 MB'lık tek bir binary'ye
sığmasının sebebi bu.

Yukarıdaki "What this page is not telling you" bölümü de aynı sebepten var: hesap
yeni, yıldızlar tek haneli ve dil dağılımı Python'a fena hâlde kayık. Bunları
saklamak yerine ölçüp yazmak bana daha doğru geliyor.

</details>

## Reach me

**berlaylc2138@gmail.com** · [@KaramelliS](https://github.com/KaramelliS)

Open to interesting problems, especially anything involving a protocol nobody
documented.
