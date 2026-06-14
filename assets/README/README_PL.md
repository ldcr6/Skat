<div align="center">

<img src="../../assets/banner.png" alt="Skat" height="56">

# Skat: Spersonalizowane korepetycje natywne dla agent贸w


<p align="center">
  <a href="../../README.md"><img alt="English" height="40" src="https://img.shields.io/badge/English-CDCFD4"></a>&nbsp;
  <a href="README_CN.md"><img alt="绠�浣撲腑鏂? height="40" src="https://img.shields.io/badge/绠�浣撲腑鏂?CDCFD4"></a>&nbsp;
  <a href="README_JA.md"><img alt="鏃ユ湰瑾? height="40" src="https://img.shields.io/badge/鏃ユ湰瑾?CDCFD4"></a>&nbsp;
  <a href="README_ES.md"><img alt="Espa帽ol" height="40" src="https://img.shields.io/badge/Espa帽ol-CDCFD4"></a>&nbsp;
  <a href="README_FR.md"><img alt="Fran莽ais" height="40" src="https://img.shields.io/badge/Fran莽ais-CDCFD4"></a>&nbsp;
  <a href="README_AR.md"><img alt="Arabic" height="40" src="https://img.shields.io/badge/Arabic-CDCFD4"></a>&nbsp;
  <a href="README_RU.md"><img alt="袪褍褋褋泻懈泄" height="40" src="https://img.shields.io/badge/袪褍褋褋泻懈泄-CDCFD4"></a>&nbsp;
  <a href="README_HI.md"><img alt="Hindi" height="40" src="https://img.shields.io/badge/Hindi-CDCFD4"></a>&nbsp;
  <a href="README_PT.md"><img alt="Portugu锚s" height="40" src="https://img.shields.io/badge/Portugu锚s-CDCFD4"></a>&nbsp;
  <a href="README_TH.md"><img alt="Thai" height="40" src="https://img.shields.io/badge/Thai-CDCFD4"></a>&nbsp;
  <a href="README_PL.md"><img alt="Polski" height="40" src="https://img.shields.io/badge/Polski-BCDCF7"></a>
</p>

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Next.js 16](https://img.shields.io/badge/Next.js-16-000000?style=flat-square&logo=next.js&logoColor=white)](https://nextjs.org/)
[![License](https://img.shields.io/badge/License-Apache_2.0-blue?style=flat-square)](../../LICENSE)
[![GitHub release](https://img.shields.io/github/v/release/ldcr6/Skat?style=flat-square&color=brightgreen)](https://github.com/ldcr6/Skat/releases)

[![Discord](https://img.shields.io/badge/Discord-Community-5865F2?style=flat-square&logo=discord&logoColor=white)](https://discord.gg/eRsjPgMU4t)
[![Feishu](https://img.shields.io/badge/Feishu-Group-00D4AA?style=flat-square&logo=feishu&logoColor=white)](../../Communication.md)
[![WeChat](https://img.shields.io/badge/WeChat-Group-07C160?style=flat-square&logo=wechat&logoColor=white)](https://github.com/ldcr6/Skat/issues/78)

[Funkcje](#key-features) 路 [Jak zacz膮膰](#get-started) 路 [Odkrywaj](#explore-skat) 路 [TutorBot](#tutorbot) 路 [CLI](#skat-cli) 路 [Multi-u偶ytkownik](#multi-user) 路 [Spo艂eczno艣膰](#community)

</div>

---

> 馃 **Ka偶da forma wsp贸艂tworzenia jest mile widziana!** Zapoznaj si臋 z naszym [Przewodnikiem dla kontrybutor贸w](../../CONTRIBUTING.md), w kt贸rym opisali艣my strategi臋 ga艂臋zi, standardy kodu oraz pierwsze kroki.
>
> 馃椇锔?**Roadmapa** prowadzona jest jawnie pod adresem [`ldcr6/Skat#498`](https://github.com/ldcr6/Skat/issues/498) 鈥?komentuj, aby g艂osowa膰 na elementy lub proponowa膰 nowe.

### 馃摝 Wydania





<details>
<summary><b>Starsze wydania (ponad 2 tygodnie temu)</b></summary>
































</details>

### 馃摪 Aktualno艣ci








<a id="key-features"></a>
## 鉁?Kluczowe funkcje

**Powierzchnie pracy**

- Chat 鈥?Chat, Solve, Quiz, Research oraz Visualize wsp贸艂dziel膮 jedn膮 sesj臋, baz臋 wiedzy i histori臋 cytat贸w, wi臋c mo偶na eskalowa膰 w trakcie rozmowy bez utraty kontekstu.
- Co-Writer 鈥?przestrze艅 Markdown z widokiem podzielonym, w kt贸rej dowolne zaznaczenie mo偶na przepisa膰, rozwin膮膰 lub skr贸ci膰, opcjonalnie zakotwiczone w Twoim KB lub w sieci. Wersje robocze zapisuj膮 si臋 prosto do notatnik贸w.
- Book Engine 鈥?potok wieloagentowy kompiluje Twoje materia艂y w interaktywne 鈥炁紋we ksi膮偶ki鈥?z 13 typami blok贸w: quizy, fiszki, osie czasu, grafy poj臋膰, osadzony viewer GeoGebra, animacje i inne. Strony s膮 oznaczone odciskami palc贸w KB, wi臋c dryf jest wykrywalny.

**Twoja biblioteka**

- Knowledge Bases 鈥?wersjonowane zbiory gotowe dla RAG, w ca艂o艣ci na LlamaIndex. Ka偶de (ponowne) indeksowanie jest 艣ledzone, por贸wnywalne i mo偶na je cofn膮膰.
- Space 鈥?osobista biblioteka powt贸rek 艂膮cz膮ca histori臋 czatu, notatniki, bank pyta艅 oraz Skills tworzone przez u偶ytkownika (`SKILL.md`), kt贸re zmieniaj膮 person臋 Skat.
- Tr贸jwarstwowa Memory 鈥?append-only 艣lady L1, kurowane fakty per-powierzchnia L2 z cytatami oraz synteza mi臋dzypowierzchniowa L3. Inspektowalny workbench i Memory Graph pozwalaj膮 audytowa膰, *dlaczego* Skat wie to, co wie.

**Rozszerzalno艣膰 i kontrola**

- Komponowalne narz臋dzia 鈥?RAG, wyszukiwanie webowe, wykonanie kodu, rozumowanie, brainstorming, wyszukiwanie artyku艂贸w, analiza GeoGebra oraz pomocnicy czatu (`ask_user`, `web_fetch`, `write_note`, `list_notebook`, `github_query`). Serwery MCP podpinaj膮 si臋 obok wbudowanych narz臋dzi.
- Osobiste TutorBoty 鈥?trwa艂e, autonomiczne korepetytorzy, ka偶dy z w艂asnym workspace, Soul, Skills i kana艂ami (Telegram, Discord, Slack, Matrix, Zulip, 鈥?. Zbudowane na [nanobot](https://github.com/ldcr6/nanobot).
- Zunifikowane Settings 鈥?jeden workbench draft / Apply dla wygl膮du, modeli, embedding贸w, wyszukiwania, capabilities, memory, serwer贸w MCP oraz narz臋dzi, ze wsp贸lnym 艣ledzeniem kosztu per wywo艂anie.
- CLI natywne dla agent贸w 鈥?ka偶da funkcja, KB, sesja oraz TutorBot dost臋pne jednym poleceniem; bogate wyj艣cie dla ludzi, ustrukturyzowany JSON dla agent贸w. Przeka偶 dowolnemu LLM-owi z narz臋dziami plik [`SKILL.md`](../../SKILL.md) i sam pokieruje Skat.
- Opcjonalne uwierzytelnianie 鈥?domy艣lnie wy艂膮czone; w艂膮cz dla wdro偶e艅 wielou偶ytkownikowych z bcrypt + JWT, panelem administratora oraz opcjonalnym sidecarem PocketBase / OAuth.

---

<a id="get-started"></a>
## 馃殌 Jak zacz膮膰

Skat ma teraz cztery r贸wnoleg艂e 艣cie偶ki instalacji. Wszystkie korzystaj膮 z tego samego uk艂adu konfiguracji runtime:

- Ustawienia 偶yj膮 w `data/user/settings/` w bie偶膮cej przestrzeni roboczej lub pod `SKAT_HOME` / `skat start --home`, je艣li wybierzesz jedn膮 wprost.
- `model_catalog.json` przechowuje profile dostawc贸w modeli, base URL, klucze API, aktywne modele, ustawienia embedding贸w oraz wyszukiwania.
- `system.json` przechowuje porty startowe, publiczny API base, CORS, TLS oraz opcje za艂膮cznik贸w.
- `auth.json` przechowuje opcjonalny prze艂膮cznik auth oraz hash danych startowych.
- `integrations.json` przechowuje opcjonalne sidecary, takie jak PocketBase.
- `.env` w katalogu g艂贸wnym projektu nie jest ju偶 u偶ywany jako plik konfiguracyjny aplikacji.

Dla pe艂nej aplikacji lokalnej zalecana kolejno艣膰 to **wybierz workspace 鈫?zainstaluj 鈫?`skat init` 鈫?`skat start`**. `skat start` mo偶e uzupe艂ni膰 brakuj膮ce domy艣lne pliki jako siatka bezpiecze艅stwa, ale normalna konfiguracja pierwszego uruchomienia powinna i艣膰 przez `skat init`, aby porty i ustawienia modeli by艂y jawne przed startem aplikacji webowej.

### Opcja 1 鈥?Zainstaluj Skat

U偶yj tej opcji, gdy chcesz mie膰 pe艂n膮 lokaln膮 aplikacj臋 webow膮 i CLI bez klonowania repozytorium.

```bash
mkdir -p my-skat
cd my-skat
pip install -U skat
skat init
skat start
```

> 馃И **Pr贸bujesz wersji v1.4.0 beta?** PyPI normalizuje `1.4.0-beta` do `1.4.0b0`, wi臋c `pip install -U skat` pozostanie na najnowszej wersji stabilnej. W艂膮cz pre-release za pomoc膮 jednego z:
>
> ```bash
> pip install --pre -U skat      # najnowsze pre-release
> pip install -U skat==1.4.0b0   # przypnij dok艂adnie do v1.4.0-beta
> ```

`skat init` zapisuje konfiguracj臋 pod `data/user/settings/` w katalogu, w kt贸rym to uruchamiasz. Pyta o:

- Port backendu, domy艣lnie `8001`
- Port frontendu, domy艣lnie `3782`
- Powi膮zanie dostawcy LLM, base URL, klucz API oraz nazw臋 modelu
- Opcjonalnego dostawc臋 embedding贸w dla Knowledge Base / RAG

Po `skat start` otw贸rz adres frontendu wypisany w terminalu. Z domy艣lnymi portami jest to [http://127.0.0.1:3782](http://127.0.0.1:3782). Je艣li zmieni艂e艣 `frontend_port` podczas `skat init` lub p贸藕niej edytowa艂e艣 `data/user/settings/system.json`, u偶yj tego skonfigurowanego portu.

Pozostaw terminal `skat start` otwarty. Naci艣nij `Ctrl+C` w tym terminalu, aby zatrzyma膰 backend i frontend.

Uwagi:

- `skat start` uruchamia razem backend FastAPI oraz spakowany frontend Next.js.
- Spakowana aplikacja webowa nie wymaga `git clone` ani `npm install`, ale wci膮偶 potrzebuje lokalnego runtime Node.js 20+ do uruchomienia spakowanego serwera standalone Next.js.
- Je艣li 艣wiadomie pominiesz `skat init` dla szybkiego testu, aplikacja startuje z bezpiecznymi domy艣lnymi portami i pustymi ustawieniami modeli; skonfiguruj modele p贸藕niej w **Settings 鈫?Models**.

### Opcja 2 鈥?Instalacja ze 藕r贸de艂

U偶yj tej opcji, gdy rozwijasz Skat lub chcesz uruchomi膰 bezpo艣rednio z checkoutu.
U偶yj Python 3.11+ oraz Node.js 22 LTS dla najbli偶szego dopasowania do CI i Dockera.

**1. Sklonuj repozytorium**

```bash
git clone https://github.com/ldcr6/Skat.git
cd Skat
```

**2. Utw贸rz 艣rodowisko Python**

macOS / Linux z `venv`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Windows PowerShell z `venv`:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

Conda / Miniconda:

```bash
conda create -n skat python=3.11
conda activate skat
python -m pip install --upgrade pip
```

**3. Zainstaluj lokalny pakiet i zale偶no艣ci frontendu**

```bash
python -m pip install -e .
cd web
npm ci --legacy-peer-deps
cd ..
```

Je艣li celowo zmieniasz zale偶no艣ci frontendu, u偶yj `npm install --legacy-peer-deps`,
aby od艣wie偶y膰 `web/package-lock.json`, a nast臋pnie zatwierd藕 zar贸wno `web/package.json`,
jak i `web/package-lock.json`.

**4. Skonfiguruj i uruchom**

```bash
skat init
skat start
```

Instalacje ze 藕r贸de艂 u偶ywaj膮 lokalnego katalogu `web/` dla frontendu i uruchamiaj膮 go
w trybie deweloperskim Next.js. Pozostaw terminal `skat start` otwarty podczas
korzystania z aplikacji. S膮 one celowo przyjazne dla deweloper贸w i nie zapisuj膮 konfiguracji do
`.env`; edytuj `data/user/settings/*.json` lub u偶yj strony Web Settings.

Je艣li `skat start` zg艂osi istniej膮cy frontend, kt贸ry nie odpowiada, zatrzymaj
PID wypisany w komunikacie. Je艣li 偶aden proces Next.js nie dzia艂a, usu艅
przestarza艂e pliki blokady i uruchom ponownie:

```bash
rm -f web/.next/dev/lock web/.next/lock
skat start
```

Przydatne dodatki deweloperskie:

```bash
pip install -e ".[dev]"             # narz臋dzia tests/lint
pip install -e ".[tutorbot]"        # silnik TutorBot + SDK kana艂贸w
pip install -e ".[matrix]"          # kana艂 Matrix bez E2EE/libolm
pip install -e ".[matrix-e2e]"      # Matrix E2EE; wymaga libolm
pip install -e ".[math-animator]"   # dodatek Manim; wymaga LaTeX/ffmpeg/bibliotek systemowych
```

### Opcja 3 鈥?Docker

U偶yj tej opcji, gdy chcesz mie膰 pe艂n膮 aplikacj臋 webow膮 w jednym kontenerze. Obrazy s膮 publikowane do GitHub Container Registry:

- `ghcr.io/ldcr6/skat:latest` 鈥?stabilne wydanie
- `ghcr.io/ldcr6/skat:pre` 鈥?pre-release, gdy dost臋pne

```bash
docker pull ghcr.io/ldcr6/skat:latest
docker run --rm --name skat \
  -p 127.0.0.1:3782:3782 \
  -p 127.0.0.1:8001:8001 \
  -v skat-data:/app/data \
  ghcr.io/ldcr6/skat:latest
```

Nast臋pnie otw贸rz [http://127.0.0.1:3782](http://127.0.0.1:3782). Konfiguracja, klucze API, logi, pliki workspace, pami臋膰 oraz bazy wiedzy s膮 przechowywane w wolumenie `skat-data` pod `/app/data`.

Kontener automatycznie tworzy `/app/data/user/settings/*.json` przy pierwszym starcie. Mo偶esz konfigurowa膰 dostawc贸w modeli bezpo艣rednio na stronie Web Settings bez r臋cznego przygotowywania lokalnych plik贸w JSON.

Aby u偶y膰 innych port贸w hosta, zmie艅 lew膮 stron臋 mapowa艅 `-p`. Na przyk艂ad `-p 127.0.0.1:8088:3782` udost臋pnia UI webowe pod `http://127.0.0.1:8088`, podczas gdy kontener wci膮偶 nas艂uchuje na `3782`. Je艣li zmienisz porty po stronie kontenera w `/app/data/user/settings/system.json`, zrestartuj kontener i dopasuj praw膮 stron臋 ka偶dego mapowania `-p host:container` do skonfigurowanego portu kontenera.

#### 艁膮czenie z Ollama lub innymi us艂ugami hosta

Wewn膮trz kontenera Docker `localhost` odnosi si臋 do samego kontenera, a nie do Twojej maszyny hosta. Je艣li uruchamiasz Ollama, LM Studio, llama.cpp, vLLM lub inn膮 us艂ug臋 modelu na ho艣cie, u偶yj jednego z poni偶szych podej艣膰.

Opcja A 鈥?bramka hosta, zalecana dla normalnych uruchomie艅 Docker:

```bash
docker run --rm --name skat \
  -p 127.0.0.1:3782:3782 \
  -p 127.0.0.1:8001:8001 \
  --add-host=host.docker.internal:host-gateway \
  -v skat-data:/app/data \
  ghcr.io/ldcr6/skat:latest
```

Nast臋pnie w **Skat Settings 鈫?Models** ustaw Base URL dostawcy na `host.docker.internal`:

- Endpoint LLM Ollama: `http://host.docker.internal:11434/v1`
- Endpoint embedding贸w Ollama: `http://host.docker.internal:11434/api/embed`
- LM Studio: `http://host.docker.internal:1234/v1`
- llama.cpp: `http://host.docker.internal:8080/v1`

W Docker Desktop dla macOS/Windows `host.docker.internal` jest zwykle dost臋pny nawet bez `--add-host`. W Linuksie flaga `--add-host=host.docker.internal:host-gateway` jest przeno艣nym sposobem utworzenia tej nazwy hosta na nowoczesnym Docker Engine.

Opcja B 鈥?sie膰 hosta, tylko Linux:

```bash
docker run --network=host \
  -v skat-data:/app/data \
  ghcr.io/ldcr6/skat:latest
```

W trybie sieci hosta mapowanie `-p` nie jest potrzebne. Kontener wsp贸艂dzieli sie膰 hosta bezpo艣rednio, wi臋c otw贸rz domy艣lnie [http://127.0.0.1:3782](http://127.0.0.1:3782) lub `frontend_port` skonfigurowany w `/app/data/user/settings/system.json`. W tym trybie us艂ugi hosta s膮 zwykle osi膮galne pod normalnymi URL-ami localhost, takimi jak `http://127.0.0.1:11434/v1`. Sie膰 hosta wystawia porty kontenera bezpo艣rednio na ho艣cie i mo偶e powodowa膰 konflikty z istniej膮cymi us艂ugami.

Aby uruchomi膰 w tle, dodaj `-d` i 艣led藕 logi po nazwie:

```bash
docker run -d --name skat \
  -p 127.0.0.1:3782:3782 \
  -p 127.0.0.1:8001:8001 \
  -v skat-data:/app/data \
  ghcr.io/ldcr6/skat:latest
docker logs -f skat
```

Aby zatrzyma膰 uruchomienie Docker pierwszoplanowe, naci艣nij `Ctrl+C`. Je艣li u偶y艂e艣 nazwanego, od艂膮czonego
kontenera powy偶ej, uruchom `docker stop skat`. Przed uruchomieniem kolejnego kontenera
o tej samej nazwie usu艅 zatrzymany za pomoc膮 `docker rm skat`; wolumen
`skat-data` zachowuje Twoje ustawienia i workspace.

### Opcja 4 鈥?Tylko CLI

U偶yj tej opcji, gdy nie potrzebujesz Web UI. Pakiet CLI-only instaluje si臋
z lokalnego checkoutu 藕r贸de艂 zamiast z PyPI.

```bash
git clone https://github.com/ldcr6/Skat.git
cd Skat

python3 -m venv .venv-cli
source .venv-cli/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ./packaging/skat-cli
skat init --cli
skat chat
```

Windows PowerShell:

```powershell
py -3.11 -m venv .venv-cli
.\.venv-cli\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ./packaging/skat-cli
skat init --cli
skat chat
```

`skat init --cli` u偶ywa tego samego uk艂adu `data/user/settings/` co pe艂na aplikacja, ale zmienia zachowanie kreatora:

- Pomija pytania o porty backend/frontend, poniewa偶 u偶ycie CLI-only nie uruchamia aplikacji webowej.
- Nadal zapisuje domy艣lne `system.json`, `auth.json`, `integrations.json`, `model_catalog.json`, `main.yaml` oraz `agents.yaml`, aby uk艂ad runtime by艂 kompletny.
- Nadal pyta o aktywnego dostawc臋 LLM oraz model.
- Pyta, czy skonfigurowa膰 embeddingi, ale domy艣lna odpowied藕 to `No`; wybierz `Yes`, je艣li planujesz u偶ywa膰 `skat kb ...` lub narz臋dzi RAG.

Cz臋ste komendy CLI:

```bash
skat chat
skat chat --capability deep_solve --tool rag --kb my-kb
skat run chat "Explain Fourier transform"
skat run deep_solve "Solve x^2 = 4" --tool rag --kb my-kb
skat kb create my-kb --doc textbook.pdf
skat kb list
skat memory show
skat config show
```

Lokalna instalacja `skat-cli` nie dostarcza zasob贸w webowych ani zale偶no艣ci serwera.
Pozostaw checkout 藕r贸de艂 w pobli偶u, poniewa偶 instalacja editable wskazuje na niego. Je艣li
p贸藕niej zechcesz aplikacj臋 webow膮, pod膮偶aj za Opcj膮 2 w tym samym checkoutcie albo odinstaluj
lokalny pakiet CLI, zainstaluj pe艂ny pakiet PyPI za pomoc膮 `pip install -U
skat`, uruchom `skat init`, je艣li chcesz doda膰 porty webowe, a nast臋pnie uruchom
`skat start` z tej samej przestrzeni roboczej.

### Referencja konfiguracji

Strona Web Settings jest zalecanym edytorem, ale pliki to zwyk艂y JSON/YAML i mo偶na nimi zarz膮dza膰 bezpo艣rednio:

| Plik | Cel |
|:---|:---|
| `data/user/settings/model_catalog.json` | Profile dostawc贸w LLM, embedding贸w i wyszukiwania; klucze API; aktywne modele |
| `data/user/settings/system.json` | Porty backend/frontend, publiczny API base, CORS, weryfikacja SSL, katalog za艂膮cznik贸w |
| `data/user/settings/auth.json` | Opcjonalny prze艂膮cznik auth, nazwa u偶ytkownika, hash has艂a, ustawienia token贸w/cookies |
| `data/user/settings/integrations.json` | Opcjonalne ustawienia PocketBase i integracji sidecar |
| `data/user/settings/interface.json` | Preferencje j臋zyka UI / motywu / paska bocznego |
| `data/user/settings/main.yaml` | Domy艣lne zachowanie runtime i wstrzykiwanie 艣cie偶ek |
| `data/user/settings/agents.yaml` | Ustawienia temperatury i token贸w capability/tool |

Minimalna konfiguracja modelu mo偶e by膰 wykonana w przegl膮darce: otw贸rz **Settings 鈫?Models**, dodaj profil LLM, ustaw Base URL / klucz API / nazw臋 modelu i zapisz. Dodaj profil embedding贸w tylko je艣li planujesz korzysta膰 z funkcji Knowledge Base / RAG.

<a id="explore-skat"></a>
## 馃摉 Odkrywaj Skat

<div align="center">
<img src="../../assets/figs/skat-architecture.png" alt="Skat Architecture" width="800">
</div>

Refaktor v1.4.0-beta reorganizuje Skat wok贸艂 **pi臋ciu g艂贸wnych powierzchni** 鈥?Chat, Co-Writer, Book, Knowledge, Space 鈥?plus **tr贸jwarstwowa Memory**, kt贸ra le偶y pod nimi wszystkimi, oraz zunifikowany workbench **Settings**, kt贸ry eksponuje ka偶de pokr臋t艂o. Capabilities (Solve / Quiz / Research / Visualize) i narz臋dzia (RAG, web, code, reason, brainstorm, paper search, `ask_user`, `web_fetch`, `write_note`, `list_notebook`, `github_query`) komponuj膮 si臋 swobodnie na wierzchu.

### 馃挰 Chat 鈥?Zunifikowana inteligentna przestrze艅 robocza

<div align="center">
<img src="../../assets/figs/dt-chat.png" alt="Chat Workspace" width="800">
</div>

Jeden w膮tek, pi臋膰 tryb贸w, dowolne narz臋dzie. Wyb贸r capability mieszka w okienku tworzenia wiadomo艣ci; ta sama sesja, baza wiedzy, za艂膮czniki i odniesienia podr贸偶uj膮 z Tob膮 pomi臋dzy trybami 鈥?prze艂膮cz si臋 z lu藕nego pytania w wieloagentowe rozwi膮zywanie, w quiz, w pe艂ny raport badawczy, bez utraty kontekstu.

| Tryb | Co robi | Zbudowany na |
|:---|:---|:---|
| **Chat** | Elastyczna rozmowa z dowolnym narz臋dziem; wybierz z RAG, wyszukiwania webowego, wykonania kodu, g艂臋bokiego rozumowania, brainstormingu, wyszukiwania artyku艂贸w, analizy GeoGebra. | RAG zasilany przez LlamaIndex + rejestr narz臋dzi |
| **Solve** | Wieloetapowy plan 鈫?zbadaj 鈫?rozwi膮偶 鈫?zweryfikuj, z precyzyjnymi cytatami 藕r贸de艂. | Silnik agentowy (`deep_solve`) |
| **Quiz** | Auto-walidowane generowanie pyta艅 ugruntowane w Twoim KB; tworzy okienko follow-up dla ka偶dego pytania. | Silnik agentowy (`deep_question`) |
| **Research** | Dekomponuje temat na podtematy, wysy艂a r贸wnoleg艂ych agent贸w po RAG / web / arXiv i tworzy raport z cytatami z iteracyjnymi rewizjami w trybie append. | Przebudowany `pipeline.py` (~45% mniejszy, cytaty + iteracyjne raportowanie zachowane) |
| **Visualize** | Generuje diagramy SVG, wykresy Chart.js, grafy Mermaid, interaktywne strony HTML **lub** filmy / storyboardy Manim 鈥?analizator wybiera odpowiedni `render_type`. | Potok Visualize (w艂膮czony Animator) |

**Nowe narz臋dzia czatu** dostarczone z refaktorem: `ask_user` (zadaje ustrukturyzowane pytanie wyja艣niaj膮ce w po艂owie tury), `web_fetch` (pobiera konkretny URL do kontekstu), `write_note` / `list_notebook` (zapisuje i listuje rekordy notatnik贸w z powierzchni czatu) oraz `github_query` (wyszukiwanie issue / PR / repo). Narz臋dzia pozostaj膮 **oddzielone od przep艂yw贸w pracy** 鈥?ka偶dy tryb pozwala w艂膮cza膰 lub wy艂膮cza膰 narz臋dzia per tura.

Sesja przenosi r贸wnie偶 **skumulowany inwentarz 藕r贸de艂** pomi臋dzy turami, wi臋c cytaty z wcze艣niejszych trafie艅 RAG / web pozostaj膮 mo偶liwe do ponownego u偶ycia p贸藕niej w tej samej rozmowie.

### 鉁嶏笍 Co-Writer 鈥?Wielodokumentowa przestrze艅 pisania AI

<div align="center">
<img src="../../assets/figs/dt-cowriter.png" alt="Co-Writer" width="800">
</div>

Co-Writer to workbench Markdown z widokiem podzielonym (surowy edytor po lewej, podgl膮d na 偶ywo po prawej) dla notatek, raport贸w, samouczk贸w i wersji roboczych wspomaganych AI. Ka偶dy dokument 偶yje we w艂asnej przestrzeni roboczej z autozapisem, pobieralnym Markdown i jednym klikni臋ciem **Save to Notebook**.

Zaznacz dowolny tekst i wybierz **Rewrite**, **Expand** lub **Shorten** 鈥?ka偶da akcja dzia艂a jako 艣ledzona edycja agenta, kt贸ra mo偶e opcjonalnie czerpa膰 z bazy wiedzy lub sieci. Co-Writer renderuje standardowy Markdown / CommonMark / GFM (tabele, kod, matematyka, diagramy przep艂ywu, diagramy sekwencji), wspiera furtk臋 tag贸w HTML (`<sub>`, `<sup>`, `<abbr>`, `<mark>`) i zawiera szablon startowy dostrojony do dokument贸w produktowych Skat i notatek do nauki.

### 馃摉 Book Engine 鈥?Interaktywne 鈥炁紋we ksi膮偶ki鈥?
<div align="center">
<img src="../../assets/figs/dt-book.png" alt="Book Engine" width="800">
</div>

Daj Skat temat, wska偶 mu Twoj膮 baz臋 wiedzy, a wyprodukuje strukturaln膮, interaktywn膮 ksi膮偶k臋 鈥?nie statyczny eksport, lecz 偶ywy dokument, kt贸ry mo偶esz czyta膰, samodzielnie odpytywa膰 i omawia膰 w kontek艣cie.

Za kulisami potok wieloagentowy zajmuje si臋 ci臋偶k膮 robot膮: proponowaniem konspektu, pobieraniem odpowiednich 藕r贸de艂 z Twojego KB, syntez膮 drzewa rozdzia艂贸w, planowaniem ka偶dej strony i kompilowaniem ka偶dego bloku. Ty pozostajesz w kontroli 鈥?przejrzyj propozycj臋, zmie艅 kolejno艣膰 rozdzia艂贸w i rozmawiaj obok dowolnej strony.

Strony s膮 sk艂adane z 13 typ贸w blok贸w 鈥?tekst, callout, quiz, fiszki, kod, rysunek, deep dive, animacja, demo interaktywne (teraz w艂膮cznie z **GeoGebra viewer**), o艣 czasu, graf poj臋膰, sekcja i notatka u偶ytkownika 鈥?ka偶dy renderowany ze swoim w艂asnym komponentem interaktywnym. Strony ksi膮偶ki s膮 oznaczone odciskami palc贸w wzgl臋dem ich 藕r贸d艂owego KB; `skat book health` raportuje dryf, a `skat book refresh-fingerprints` czy艣ci przestarza艂e strony, gdy 藕r贸d艂a si臋 zmieniaj膮.

### 馃摎 Knowledge Bases 鈥?Biblioteki dokument贸w gotowe dla RAG

<div align="center">
<img src="../../assets/figs/dt-kb.png" alt="Knowledge Bases" width="800">
</div>

Dedykowana przestrze艅 robocza dla kolekcji dokument贸w zasilaj膮cych RAG. Ka偶da baza wiedzy ma cztery zak艂adki:

- **Files** 鈥?Przegl膮daj przes艂ane 藕r贸d艂a, podgl膮daj PDF-y inline i zobacz rozmiar / status per plik.
- **Add documents** 鈥?Wrzucaj PDF-y, pliki Office (DOCX / XLSX / PPTX), Markdown, zwyk艂y tekst oraz szeroki zakres typ贸w plik贸w kodu / danych. Dokumenty s膮 automatycznie kierowane przez odpowiedni ekstraktor.
- **Index versions** 鈥?Ka偶de (ponowne) indeksowanie to 艣ledzona wersja. Cofnij si臋 do wcze艣niejszego indeksu, por贸wnaj modele embedding贸w lub zbadaj statystyki chunkingu bez utraty poprzedniej kompilacji.
- **Settings** 鈥?Wybierz dostawc臋 / model embedding贸w, parametry chunkingu oraz reranker dla KB. Domy艣lne warto艣ci s膮 dziedziczone z Twoich globalnych profili LLM i embedding贸w.

Indeksowanie zbudowane jest na **LlamaIndex** end-to-end (poprzedni podzia艂 na dwa potoki zosta艂 skonsolidowany w refaktorze v1.4), z bezpieczn膮 ponown膮 indeksacj膮, wykrywaniem niedopasowania embedding贸w i odporn膮 obs艂ug膮 uszkodzonych zapisanych wektor贸w.

### 馃寪 Space 鈥?Twoja osobista biblioteka nauki

<div align="center">
<img src="../../assets/figs/dt-space.png" alt="Space" width="800">
</div>

Space jest odpowiednikiem **odczyt / przegl膮d** dla aktywnych powierzchni. Tam, gdzie Chat / Co-Writer / Book s膮 miejscem, gdzie *produkujesz*, Space jest miejscem, gdzie wszystko, co produkujesz, mieszka, przeszukiwalne i odtwarzalne.

- **Chat History** 鈥?Ka偶da rozmowa we wszystkich trybach, ze zmian膮 nazwy tytu艂u, usuwaniem i wznawianiem; usuwanie poszczeg贸lnych tur jest wspierane w ka偶dym punkcie wej艣cia.
- **Notebooks** 鈥?Zapisuj wyj艣cia z Chat, Research i Co-Writer w skategoryzowanych, oznaczonych kolorem notatnikach; ka偶dy rekord linkuje z powrotem do 藕r贸d艂owej sesji i powierzchni.
- **Question Bank** 鈥?Ka偶de auto-generowane pytanie quizowe, mo偶liwe do dodania do zak艂adek i wzmiankowania @-em w czacie, aby rozumowa膰 nad przesz艂膮 wydajno艣ci膮.
- **Skills** 鈥?Pliki `SKILL.md` tworzone przez u偶ytkownika, kt贸re definiuj膮 persony nauczania (nazwa, opis, wyzwalacze, tre艣膰). Gdy aktywne, skill jest wstrzykiwany w system prompt czatu 鈥?zamieniaj膮c Skat w sokratejskiego tutora, asystenta badawczego lub dowoln膮 rol臋, kt贸r膮 zaprojektujesz.

### 馃 Memory 鈥?Architektura tr贸jwarstwowa

<div align="center">
<img src="../../assets/figs/dt-memory.png" alt="Memory Workbench" width="800">
</div>

Memory Skat jest teraz **tr贸jwarstwowym potokiem** z inspektowalnym workbenchem pod `/memory`. Dwuplikowy model v1 `SUMMARY.md` / `PROFILE.md` znikn膮艂; wszystko jest migrowane do nowego uk艂adu przy pierwszym starcie.

| Warstwa | Rola | Magazyn |
|:---|:---|:---|
| **L1 路 Lustro przestrzeni roboczej** (LIVE) | Append-only 艣lad ka偶dej interakcji, per powierzchnia, per dzie艅. Bezstratny zapis tego, co rzeczywi艣cie si臋 wydarzy艂o. | `trace/<surface>/<YYYY-MM-DD>.jsonl` |
| **L2 路 Podsumowania per powierzchnia** (CURATED) | Fakty specyficzne dla powierzchni wyekstrahowane przez konsolidator. Ka偶dy fakt niesie cytaty przypis贸w z powrotem do 艣lad贸w L1. Wspiera per-doc **Update / Audit / Dedup**. | `L2/<surface>.md` |
| **L3 路 Wiedza mi臋dzypowierzchniowa** (SYNTHESIS) | Synteza mi臋dzypowierzchniowa: Tw贸j `profile`, o艣 czasu `recent`, `scope` wiedzy oraz `preferences`. Hedgowane stwierdzenia, ka偶de poparte dowodem L2. | `L3/<recent\|profile\|scope\|preferences>.md` |

Siedem powierzchni zasila potok: **chat, notebook, quiz, kb, book, tutorbot, cowriter**. Konsolidator jest sterowany przez LLM i dzia艂a asynchronicznie (`POST /memory/runs/start`) 鈥?mo偶esz odpali膰 go z workbencha, obserwowa膰 propagacj臋 L1 鈫?L2 鈫?L3 i edytowa膰 dowoln膮 warstw臋 r臋cznie.

<div align="center">
<img src="../../assets/figs/dt-memgraph.png" alt="Memory Graph" width="800">
</div>

**Memory Graph** (`/memory/graph`) renderuje wszystkie trzy warstwy naraz: synteza L3 w centrum, fakty L2 w 艣rodkowym pier艣cieniu, 艣lady L1 na zewn膮trz, pogrupowane wed艂ug powierzchni. Najed藕 na dowolny w臋ze艂, aby zobaczy膰 podgl膮d inline; kliknij, aby zablokowa膰 pod艣wietlenie i prze艣ledzi膰 referencje L3 鈫?L2 鈫?L1 do wewn膮trz, aby m贸c audytowa膰, *dlaczego* Skat 鈥瀢ie鈥?co艣 o Tobie.

### 鈿欙笍 Settings 鈥?Zunifikowane centrum kontroli

<div align="center">
<img src="../../assets/figs/dt-settings.png" alt="Settings" width="800">
</div>

Powierzchnia ustawie艅 zosta艂a zunifikowana w v1.4 i podzielona wed艂ug trosk, z modelem draft / **Apply**, wi臋c zmiany s膮 atomowe i mo偶na je cofn膮膰 przed zapisem:

- **Appearance** 鈥?J臋zyk UI i motyw (Cream, Snow, Dark, Glass).
- **Status** 鈥?Sonda zdrowia na 偶ywo dla LLM, embedding贸w, wyszukiwania i backend贸w magazynu.
- **LLM**, **Embedding**, **Search** 鈥?Katalog dostawc贸w, base URL-e, klucze API i wyb贸r aktywnego modelu. Aktywne modele s膮 wybierane z katalogu, wi臋c ka偶da powierzchnia pozostaje w synchronizacji.
- **Capabilities** 鈥?Tunable per-capability (chunking, bud偶et LLM, polityki dedup i referencji, max iteracji) dla Chat, Solve, Quiz, Research, Visualize oraz Co-Writer. Wsparte przez zunifikowan膮 kopert臋 `emit_capability_result` oraz wsp贸lny `UsageTracker`, kt贸ry eksponuje koszt per wywo艂anie.
- **Memory** 鈥?Prze艂膮cz uruchomienia konsolidatora, skonfiguruj rytm i bud偶et oraz wejd藕 do workbencha pami臋ci.
- **MCP servers** 鈥?Zarejestruj zewn臋trzne serwery Model Context Protocol; ich narz臋dzia s膮 eksponowane obok wbudowanych.
- **Tools** 鈥?Zbadaj ka偶de wbudowane narz臋dzie, jego parametry, status (w艂膮czone / wkr贸tce) oraz t艂umaczenia statusu i18n.

Launcher 鈥濼our鈥?prowadzi nowych u偶ytkownik贸w przez stron臋, a ka偶da capability dostarcza kanoniczny `capabilities/prompts/{en,zh}/<name>.yaml`, wi臋c komunikaty statusu pozostaj膮 sp贸jne zar贸wno w j臋zyku angielskim, jak i 涓枃.

---

<a id="tutorbot"></a>
### 馃 TutorBot 鈥?Trwa艂e, autonomiczne AI-korepetytorzy

<div align="center">
<img src="../../assets/figs/tutorbot-architecture.png" alt="TutorBot Architecture" width="800">
</div>

TutorBot to nie chatbot 鈥?to **trwa艂y, wieloinstancyjny agent** zbudowany na [nanobot](https://github.com/ldcr6/nanobot). Ka偶dy TutorBot uruchamia w艂asn膮 p臋tl臋 agenta z niezale偶n膮 przestrzeni膮 robocz膮, pami臋ci膮 i osobowo艣ci膮. Utw贸rz sokratejskiego korepetytora matematyki, cierpliwego trenera pisania i rygorystycznego doradc臋 badawczego 鈥?wszyscy dzia艂aj膮cy jednocze艣nie, ka偶dy ewoluuj膮cy z Tob膮.

<div align="center">
<img src="../../assets/figs/dt-tutorbot.png" alt="TutorBot Agents" width="800">
</div>

- **Soul Templates** 鈥?Definiuj osobowo艣膰, ton i filozofi臋 nauczania Twojego tutora poprzez edytowalne pliki Soul. Wybierz spo艣r贸d wbudowanych archetyp贸w (sokratejski, motywuj膮cy, rygorystyczny) lub stw贸rz w艂asne 鈥?Soul kszta艂tuje ka偶d膮 odpowied藕.
- **Niezale偶ny workspace** 鈥?Ka偶dy bot ma w艂asny katalog z oddzieln膮 pami臋ci膮, sesjami, Skills i konfiguracj膮 鈥?w pe艂ni izolowany, ale zdolny do dost臋pu do wsp贸艂dzielonej warstwy wiedzy Skat.
- **Proaktywny Heartbeat** 鈥?Boty nie tylko odpowiadaj膮 鈥?inicjuj膮. Wbudowany system Heartbeat umo偶liwia powtarzaj膮ce si臋 przypomnienia o nauce, przypomnienia o powt贸rkach i zaplanowane zadania. Tw贸j tutor pojawia si臋 nawet wtedy, gdy Ty nie.
- **Pe艂ny dost臋p do narz臋dzi** 鈥?Ka偶dy bot si臋ga do kompletnego zestawu narz臋dzi Skat: pobieranie RAG, wykonanie kodu, wyszukiwanie webowe, wyszukiwanie artyku艂贸w akademickich, g艂臋bokie rozumowanie i brainstorming.
- **Uczenie si臋 Skills** 鈥?Naucz Twojego bota nowych zdolno艣ci, dodaj膮c pliki Skill do jego workspace. W miar臋 jak Twoje potrzeby si臋 rozwijaj膮, rozwijaj膮 si臋 te偶 mo偶liwo艣ci Twojego tutora.
- **Obecno艣膰 wielokana艂owa** 鈥?Po艂膮cz boty z Telegramem, Discordem, Slackiem, Feishu, WeChat Work, DingTalk, Matrix, QQ, WhatsApp, Emailem i wi臋cej. Tw贸j tutor spotyka Ci臋 tam, gdzie jeste艣.
- **Zesp贸艂 i Sub-Agenci** 鈥?Tw贸rz sub-agent贸w w tle lub orkiestruj zespo艂y wieloagentowe w obr臋bie pojedynczego bota dla z艂o偶onych, d艂ugo dzia艂aj膮cych zada艅.

```bash
skat bot create math-tutor --persona "Socratic math teacher who uses probing questions"
skat bot create writing-coach --persona "Patient, detail-oriented writing mentor"
skat bot list                  # Zobacz wszystkich aktywnych tutor贸w
```

---

<a id="skat-cli"></a>
### 鈱笍 Skat CLI 鈥?Interfejs natywny dla agent贸w

<div align="center">
<img src="../../assets/figs/cli-architecture.png" alt="Skat CLI Architecture" width="800">
</div>

Skat jest w pe艂ni natywny dla CLI. Ka偶da capability, baza wiedzy, sesja, memory i TutorBot s膮 dost臋pne jednym poleceniem 鈥?bez konieczno艣ci przegl膮darki. CLI s艂u偶y zar贸wno ludziom (z bogatym renderingiem terminalowym), jak i agentom AI (z ustrukturyzowanym wyj艣ciem JSON).

Przeka偶 [`SKILL.md`](../../SKILL.md) z katalogu g艂贸wnego projektu dowolnemu agentowi u偶ywaj膮cemu narz臋dzi ([nanobot](https://github.com/ldcr6/nanobot) lub dowolny LLM z dost臋pem do narz臋dzi), a b臋dzie m贸g艂 konfigurowa膰 i obs艂ugiwa膰 Skat autonomicznie.

**Wykonanie jednorazowe** 鈥?Uruchom dowoln膮 capability bezpo艣rednio z terminala:

```bash
skat run chat "Explain the Fourier transform" -t rag --kb textbook
skat run deep_solve "Prove that 鈭? is irrational" -t reason
skat run deep_question "Linear algebra" --config num_questions=5
skat run deep_research "Attention mechanisms in transformers"
skat run visualize "Draw the architecture of a transformer"
```

**Interaktywny REPL** 鈥?Trwa艂a sesja czatu z prze艂膮czaniem tryb贸w na 偶ywo:

```bash
skat chat --capability deep_solve --kb my-kb
# Wewn膮trz REPL: /cap, /tool, /kb, /history, /notebook, /config aby prze艂膮cza膰 w locie
```

**Cykl 偶ycia bazy wiedzy** 鈥?Buduj, odpytuj i zarz膮dzaj kolekcjami gotowymi dla RAG w ca艂o艣ci z terminala:

```bash
skat kb create my-kb --doc textbook.pdf       # Utw贸rz z dokumentu
skat kb add my-kb --docs-dir ./papers/         # Dodaj folder artyku艂贸w
skat kb search my-kb "gradient descent"        # Szukaj bezpo艣rednio
skat kb set-default my-kb                      # Ustaw jako domy艣ln膮 dla wszystkich polece艅
```

**Tryb podw贸jnego wyj艣cia** 鈥?Bogaty rendering dla ludzi, ustrukturyzowany JSON dla potok贸w:

```bash
skat run chat "Summarize chapter 3" -f rich    # Kolorowe, sformatowane wyj艣cie
skat run chat "Summarize chapter 3" -f json    # Zdarzenia JSON oddzielone liniami
```

**Ci膮g艂o艣膰 sesji** 鈥?Wzn贸w dowoln膮 rozmow臋 dok艂adnie tam, gdzie j膮 zostawi艂e艣:

```bash
skat session list                              # Lista wszystkich sesji
skat session open <id>                         # Wzn贸w w REPL
```

<details>
<summary><b>Pe艂na referencja polece艅 CLI</b></summary>

**Najwy偶szy poziom**

| Polecenie | Opis |
|:---|:---|
| `skat run <capability> <message>` | Uruchom dowoln膮 capability w jednej turze (`chat`, `deep_solve`, `deep_question`, `deep_research`, `math_animator`, `visualize`) |
| `skat chat` | Interaktywny REPL z opcjonalnym `--capability`, `--tool`, `--kb`, `--language` |
| `skat serve` | Uruchom serwer API Skat |

**`skat bot`**

| Polecenie | Opis |
|:---|:---|
| `skat bot list` | Lista wszystkich instancji TutorBot |
| `skat bot create <id>` | Utw贸rz i uruchom nowego bota (`--name`, `--persona`, `--model`) |
| `skat bot start <id>` | Uruchom bota |
| `skat bot stop <id>` | Zatrzymaj bota |

**`skat kb`**

| Polecenie | Opis |
|:---|:---|
| `skat kb list` | Lista wszystkich baz wiedzy |
| `skat kb info <name>` | Poka偶 szczeg贸艂y bazy wiedzy |
| `skat kb create <name>` | Utw贸rz z dokument贸w (`--doc`, `--docs-dir`) |
| `skat kb add <name>` | Dodawaj dokumenty przyrostowo |
| `skat kb search <name> <query>` | Przeszukaj baz臋 wiedzy |
| `skat kb set-default <name>` | Ustaw jako domy艣ln膮 KB |
| `skat kb delete <name>` | Usu艅 baz臋 wiedzy (`--force`) |

**`skat memory`**

| Polecenie | Opis |
|:---|:---|
| `skat memory show [file]` | Wy艣wietl pami臋膰 (`summary`, `profile` lub `all`) |
| `skat memory clear [file]` | Wyczy艣膰 pami臋膰 (`--force`) |

**`skat session`**

| Polecenie | Opis |
|:---|:---|
| `skat session list` | Lista sesji (`--limit`) |
| `skat session show <id>` | Wy艣wietl wiadomo艣ci sesji |
| `skat session open <id>` | Wzn贸w sesj臋 w REPL |
| `skat session rename <id>` | Zmie艅 nazw臋 sesji (`--title`) |
| `skat session delete <id>` | Usu艅 sesj臋 |

**`skat notebook`**

| Polecenie | Opis |
|:---|:---|
| `skat notebook list` | Lista notatnik贸w |
| `skat notebook create <name>` | Utw贸rz notatnik (`--description`) |
| `skat notebook show <id>` | Wy艣wietl rekordy notatnika |
| `skat notebook add-md <id> <path>` | Importuj markdown jako rekord |
| `skat notebook replace-md <id> <rec> <path>` | Zast膮p rekord markdown |
| `skat notebook remove-record <id> <rec>` | Usu艅 rekord |

**`skat book`**

| Polecenie | Opis |
|:---|:---|
| `skat book list` | Lista wszystkich ksi膮偶ek w workspace |
| `skat book health <book_id>` | Sprawd藕 dryf KB i zdrowie ksi膮偶ki |
| `skat book refresh-fingerprints <book_id>` | Od艣wie偶 odciski palc贸w KB i wyczy艣膰 przestarza艂e strony |

**`skat config` / `plugin` / `provider`**

| Polecenie | Opis |
|:---|:---|
| `skat config show` | Wypisz podsumowanie bie偶膮cej konfiguracji |
| `skat plugin list` | Lista zarejestrowanych narz臋dzi i capabilities |
| `skat plugin info <name>` | Poka偶 szczeg贸艂y narz臋dzia lub capability |
| `skat provider login <provider>` | Auth dostawcy (`openai-codex` logowanie OAuth; `github-copilot` waliduje istniej膮c膮 sesj臋 auth Copilot) |

</details>

---

<a id="multi-user"></a>
### 馃懃 Multi-User 鈥?Wsp贸艂dzielone wdro偶enia z przestrzeniami roboczymi per u偶ytkownik

<div align="center">
<img src="../../assets/figs/dt-multi-user.png" alt="Multi-User" width="800">
</div>

W艂膮cz uwierzytelnianie, a Skat zamienia si臋 we wdro偶enie multi-tenant z **izolowanymi przestrzeniami roboczymi per u偶ytkownik** oraz **zasobami kurowanymi przez administratora**. Pierwsza osoba, kt贸ra si臋 rejestruje, staje si臋 administratorem i konfiguruje modele, klucze API i bazy wiedzy w imieniu wszystkich pozosta艂ych. Kolejne konta s膮 tworzone przez administratora (tylko z zaproszenia), ka偶de dostaje w艂asne ograniczone czaty / pami臋膰 / notatniki / bazy wiedzy i widzi tylko LLM-y, KB i Skills, kt贸re administrator im przypisa艂.

**Szybki start (5 krok贸w):**

```bash
# 1. W艂膮cz auth w data/user/settings/auth.json:
#    {"enabled": true, "token_expire_hours": 24, "cookie_secure": false}

# 2. Zrestartuj stack webowy.
skat start

# 3. Otw贸rz http://localhost:3782/register i utw贸rz pierwsze konto.
#    Pierwsza rejestracja jest jedyn膮 publiczn膮; ten u偶ytkownik staje si臋
#    administratorem, a endpoint /register jest automatycznie zamykany.

# 4. Jako administrator przejd藕 do /admin/users 鈫?"Add user", aby
#    udost臋pni膰 konta zespo艂owi.

# 5. Dla ka偶dego u偶ytkownika kliknij ikon臋 suwaka 鈫?przypisz profile LLM,
#    bazy wiedzy i Skills. Zapisz. U偶ytkownik mo偶e ju偶 si臋 zalogowa膰 i pracowa膰.
```

**Co widzi administrator:**

- **Pe艂na strona Settings** pod `/settings` 鈥?zarz膮dzaj dostawcami LLM / embedding贸w / wyszukiwania, kluczami API, katalogami modeli oraz runtime 鈥濧pply鈥?
- **Zarz膮dzanie u偶ytkownikami** pod `/admin/users` 鈥?tw贸rz, awansuj, degraduj i usuwaj konta. Publiczny endpoint `/register` jest automatycznie zamykany, gdy istnieje pierwszy administrator; dalsze konta przechodz膮 przez `POST /api/v1/auth/users` (tylko admin).
- **Edytor grant贸w** 鈥?dla ka偶dego nieadminowego u偶ytkownika wybierz profile modeli, bazy wiedzy i Skills, kt贸rych mo偶e u偶ywa膰. Granty nios膮 **tylko logiczne ID**; klucze API nigdy nie przekraczaj膮 granicy grantu.
- **艢cie偶ka audytu** 鈥?ka偶da zmiana grantu i dost臋p do przypisanego zasobu s膮 dopisywane do `multi-user/_system/audit/usage.jsonl`.

**Co dostaj膮 zwykli u偶ytkownicy:**

- **Izolowana przestrze艅 robocza** pod `multi-user/<uid>/` 鈥?w艂asna historia czatu (`chat_history.db`), pami臋膰 (`SUMMARY.md` / `PROFILE.md`), notatniki i osobiste bazy wiedzy. Domy艣lnie nic nie jest wsp贸艂dzielone.
- **Dost臋p tylko do odczytu** do baz wiedzy i Skills przypisanych przez admina, eksponowane inline obok ich w艂asnych zasob贸w z odznak膮 鈥濧ssigned by admin鈥?
- **Zredagowana strona Settings** 鈥?tylko motyw, j臋zyk i podsumowanie przyznanych modeli. Klucze API, base URL-e i endpointy dostawc贸w nigdy nie s膮 zwracane dla 偶膮da艅 nieadministratora.
- **Ograniczone LLM** 鈥?tury czatu s膮 kierowane przez model przypisany przez admina. Je艣li 偶aden LLM nie jest przyznany, tura jest odrzucana z g贸ry (偶adnego cichego fallbacku do kluczy admina).

**Uk艂ad przestrzeni roboczej:**

```
multi-user/
鈹溾攢鈹� _system/
鈹?  鈹溾攢鈹� auth/users.json          # Zhashowane dane uwierzytelniaj膮ce, role
鈹?  鈹溾攢鈹� auth/auth_secret         # Sekret podpisuj膮cy JWT (auto-generowany)
鈹?  鈹溾攢鈹� grants/<uid>.json        # Granty zasob贸w per u偶ytkownik (zarz膮dzane przez admina)
鈹?  鈹斺攢鈹� audit/usage.jsonl        # 艢cie偶ka audytu
鈹斺攢鈹� <uid>/
    鈹溾攢鈹� user/
    鈹?  鈹溾攢鈹� chat_history.db
    鈹?  鈹溾攢鈹� settings/interface.json
    鈹?  鈹斺攢鈹� workspace/{chat,co-writer,book,...}
    鈹溾攢鈹� memory/{SUMMARY.md,PROFILE.md}
    鈹斺攢鈹� knowledge_bases/...
```

**Referencja konfiguracji:**

| Ustawienie | Wymagane | Opis |
|:---|:---|:---|
| `data/user/settings/auth.json: enabled` | Tak | Ustaw na `true`, aby w艂膮czy膰 auth multi-user. Domy艣lnie `false` (tryb single-user 鈥?wsz臋dzie 艣cie偶ki admina). |
| `multi-user/_system/auth/auth_secret` | Zalecane | Sekret podpisuj膮cy JWT. Auto-generowany przy pierwszym uwierzytelnionym starcie, je艣li brak. |
| `data/user/settings/auth.json: token_expire_hours` | Nie | Czas 偶ycia JWT; domy艣lnie `24`. |
| `data/user/settings/auth.json: username/password_hash` | Nie | Opcjonalne dane startowe headless single-user. Pozostaw puste, gdy u偶ywasz rejestracji przez przegl膮dark臋. |
| `data/user/settings/system.json` | Nie | `skat start` wyprowadza flagi auth frontendu oraz API base z ustawie艅 runtime. |

> 鈿狅笍 **Tryb PocketBase (ustawiony `integrations.pocketbase_url`) jest tylko single-user.** Domy艣lny schemat PocketBase nie ma pola `role` w `users` (ka偶de logowanie rozstrzyga si臋 jako `role=user`, nie mo偶na utworzy膰 admina), a zapytania `sessions` / `messages` / `turns` nie s膮 filtrowane po `user_id`. Wdro偶enia multi-user musz膮 zachowa膰 puste `integrations.pocketbase_url` i u偶ywa膰 domy艣lnego backendu JSON/SQLite.

> 鈿狅笍 **Zalecenie pojedynczego procesu.** Promocja pierwszy-u偶ytkownik-zostaje-adminem jest chroniona w-procesowym `threading.Lock`. Wdro偶enia wielo-workerowe powinny aprowizowa膰 pierwszego admina offline (start z `auth.json.enabled=false`, zarejestruj admina przez przep艂yw startowy, nast臋pnie ustaw `auth.json.enabled=true`) lub oprze膰 magazyn u偶ytkownik贸w na systemie zewn臋trznym.

<a id="community"></a>
## 馃寪 Spo艂eczno艣膰 i ekosystem

Skat stoi na ramionach wybitnych projekt贸w open-source:

| Projekt | Rola w Skat |
|:---|:---|
| [**nanobot**](https://github.com/ldcr6/nanobot) | Ultralekki silnik agenta zasilaj膮cy TutorBot |
| [**LlamaIndex**](https://github.com/run-llama/llama_index) | Kr臋gos艂up potoku RAG i indeksowania dokument贸w |
| [**ManimCat**](https://github.com/Wing900/ManimCat) | Generowanie animacji matematycznych sterowane AI dla Math Animator |

**Z ekosystemu ldcr6:**

| [鈿?LightRAG](https://github.com/ldcr6/LightRAG) | [馃 AutoAgent](https://github.com/ldcr6/AutoAgent) | [馃敩 AI-Researcher](https://github.com/ldcr6/AI-Researcher) | [馃К nanobot](https://github.com/ldcr6/nanobot) |
|:---:|:---:|:---:|:---:|
| Prosty i szybki RAG | Framework agenta bez kodu | Zautomatyzowane badania | Ultralekki agent AI |


## 馃 Wsp贸艂tworzenie

<div align="center">

Mamy nadziej臋, 偶e Skat stanie si臋 prezentem dla spo艂eczno艣ci. 馃巵

<a href="https://github.com/ldcr6/Skat/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=ldcr6/Skat&max=999" alt="Contributors" />
</a>

</div>

Zobacz [CONTRIBUTING.md](../../CONTRIBUTING.md), aby zapozna膰 si臋 z wytycznymi dotycz膮cymi konfiguracji 艣rodowiska deweloperskiego, standard贸w kodu i przep艂ywu pull request.

## 猸?Historia gwiazdek

<div align="center">

<a href="https://www.star-history.com/#ldcr6/Skat&type=timeline&legend=top-left">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=ldcr6/Skat&type=timeline&theme=dark&legend=top-left" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=ldcr6/Skat&type=timeline&legend=top-left" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=ldcr6/Skat&type=timeline&legend=top-left" />
  </picture>
</a>

</div>

<p align="center">
 <a href="https://www.star-history.com/ldcr6/skat">
  <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/badge?repo=ldcr6/Skat&theme=dark" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/badge?repo=ldcr6/Skat" />
   <img alt="Star History Rank" src="https://api.star-history.com/badge?repo=ldcr6/Skat" />
  </picture>
 </a>
</p>

<div align="center">

**[Skat](https://github.com/ldcr6)**

[猸?Oznacz nas gwiazdk膮](https://github.com/ldcr6/Skat/stargazers) 路 [馃悰 Zg艂o艣 b艂膮d](https://github.com/ldcr6/Skat/issues) 路 [馃挰 Dyskusje](https://github.com/ldcr6/Skat/discussions)

---

Na licencji [Apache License 2.0](../../LICENSE).

<p>
  <img src="https://visitor-badge.laobi.icu/badge?page_id=ldcr6.Skat&style=for-the-badge&color=00d4ff" alt="Views">
</p>

</div>
