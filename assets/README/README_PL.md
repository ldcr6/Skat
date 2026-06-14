<div align="center">

<img src="../../assets/logo.png" alt="Skat" width="140" style="border-radius: 15px;">

# Skat: Spersonalizowane korepetycje natywne dla agentów


<p align="center">
  <a href="../../README.md"><img alt="English" height="40" src="https://img.shields.io/badge/English-CDCFD4"></a>&nbsp;
  <a href="README_CN.md"><img alt="简体中文" height="40" src="https://img.shields.io/badge/简体中文-CDCFD4"></a>&nbsp;
  <a href="README_JA.md"><img alt="日本語" height="40" src="https://img.shields.io/badge/日本語-CDCFD4"></a>&nbsp;
  <a href="README_ES.md"><img alt="Español" height="40" src="https://img.shields.io/badge/Español-CDCFD4"></a>&nbsp;
  <a href="README_FR.md"><img alt="Français" height="40" src="https://img.shields.io/badge/Français-CDCFD4"></a>&nbsp;
  <a href="README_AR.md"><img alt="Arabic" height="40" src="https://img.shields.io/badge/Arabic-CDCFD4"></a>&nbsp;
  <a href="README_RU.md"><img alt="Русский" height="40" src="https://img.shields.io/badge/Русский-CDCFD4"></a>&nbsp;
  <a href="README_HI.md"><img alt="Hindi" height="40" src="https://img.shields.io/badge/Hindi-CDCFD4"></a>&nbsp;
  <a href="README_PT.md"><img alt="Português" height="40" src="https://img.shields.io/badge/Português-CDCFD4"></a>&nbsp;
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

[Funkcje](#key-features) · [Jak zacząć](#get-started) · [Odkrywaj](#explore-skat) · [TutorBot](#tutorbot) · [CLI](#skat-cli) · [Multi-użytkownik](#multi-user) · [Społeczność](#community)

</div>

---

> 🤝 **Każda forma współtworzenia jest mile widziana!** Zapoznaj się z naszym [Przewodnikiem dla kontrybutorów](../../CONTRIBUTING.md), w którym opisaliśmy strategię gałęzi, standardy kodu oraz pierwsze kroki.
>
> 🗺️ **Roadmapa** prowadzona jest jawnie pod adresem [`ldcr6/Skat#498`](https://github.com/ldcr6/Skat/issues/498) — komentuj, aby głosować na elementy lub proponować nowe.

### 📦 Wydania





<details>
<summary><b>Starsze wydania (ponad 2 tygodnie temu)</b></summary>
































</details>

### 📰 Aktualności








<a id="key-features"></a>
## ✨ Kluczowe funkcje

**Powierzchnie pracy**

- Chat — Chat, Solve, Quiz, Research oraz Visualize współdzielą jedną sesję, bazę wiedzy i historię cytatów, więc można eskalować w trakcie rozmowy bez utraty kontekstu.
- Co-Writer — przestrzeń Markdown z widokiem podzielonym, w której dowolne zaznaczenie można przepisać, rozwinąć lub skrócić, opcjonalnie zakotwiczone w Twoim KB lub w sieci. Wersje robocze zapisują się prosto do notatników.
- Book Engine — potok wieloagentowy kompiluje Twoje materiały w interaktywne „żywe książki” z 13 typami bloków: quizy, fiszki, osie czasu, grafy pojęć, osadzony viewer GeoGebra, animacje i inne. Strony są oznaczone odciskami palców KB, więc dryf jest wykrywalny.

**Twoja biblioteka**

- Knowledge Bases — wersjonowane zbiory gotowe dla RAG, w całości na LlamaIndex. Każde (ponowne) indeksowanie jest śledzone, porównywalne i można je cofnąć.
- Space — osobista biblioteka powtórek łącząca historię czatu, notatniki, bank pytań oraz Skills tworzone przez użytkownika (`SKILL.md`), które zmieniają personę Skat.
- Trójwarstwowa Memory — append-only ślady L1, kurowane fakty per-powierzchnia L2 z cytatami oraz synteza międzypowierzchniowa L3. Inspektowalny workbench i Memory Graph pozwalają audytować, *dlaczego* Skat wie to, co wie.

**Rozszerzalność i kontrola**

- Komponowalne narzędzia — RAG, wyszukiwanie webowe, wykonanie kodu, rozumowanie, brainstorming, wyszukiwanie artykułów, analiza GeoGebra oraz pomocnicy czatu (`ask_user`, `web_fetch`, `write_note`, `list_notebook`, `github_query`). Serwery MCP podpinają się obok wbudowanych narzędzi.
- Osobiste TutorBoty — trwałe, autonomiczne korepetytorzy, każdy z własnym workspace, Soul, Skills i kanałami (Telegram, Discord, Slack, Matrix, Zulip, …). Zbudowane na [nanobot](https://github.com/ldcr6/nanobot).
- Zunifikowane Settings — jeden workbench draft / Apply dla wyglądu, modeli, embeddingów, wyszukiwania, capabilities, memory, serwerów MCP oraz narzędzi, ze wspólnym śledzeniem kosztu per wywołanie.
- CLI natywne dla agentów — każda funkcja, KB, sesja oraz TutorBot dostępne jednym poleceniem; bogate wyjście dla ludzi, ustrukturyzowany JSON dla agentów. Przekaż dowolnemu LLM-owi z narzędziami plik [`SKILL.md`](../../SKILL.md) i sam pokieruje Skat.
- Opcjonalne uwierzytelnianie — domyślnie wyłączone; włącz dla wdrożeń wieloużytkownikowych z bcrypt + JWT, panelem administratora oraz opcjonalnym sidecarem PocketBase / OAuth.

---

<a id="get-started"></a>
## 🚀 Jak zacząć

Skat ma teraz cztery równoległe ścieżki instalacji. Wszystkie korzystają z tego samego układu konfiguracji runtime:

- Ustawienia żyją w `data/user/settings/` w bieżącej przestrzeni roboczej lub pod `SKAT_HOME` / `skat start --home`, jeśli wybierzesz jedną wprost.
- `model_catalog.json` przechowuje profile dostawców modeli, base URL, klucze API, aktywne modele, ustawienia embeddingów oraz wyszukiwania.
- `system.json` przechowuje porty startowe, publiczny API base, CORS, TLS oraz opcje załączników.
- `auth.json` przechowuje opcjonalny przełącznik auth oraz hash danych startowych.
- `integrations.json` przechowuje opcjonalne sidecary, takie jak PocketBase.
- `.env` w katalogu głównym projektu nie jest już używany jako plik konfiguracyjny aplikacji.

Dla pełnej aplikacji lokalnej zalecana kolejność to **wybierz workspace → zainstaluj → `skat init` → `skat start`**. `skat start` może uzupełnić brakujące domyślne pliki jako siatka bezpieczeństwa, ale normalna konfiguracja pierwszego uruchomienia powinna iść przez `skat init`, aby porty i ustawienia modeli były jawne przed startem aplikacji webowej.

### Opcja 1 — Zainstaluj Skat

Użyj tej opcji, gdy chcesz mieć pełną lokalną aplikację webową i CLI bez klonowania repozytorium.

```bash
mkdir -p my-skat
cd my-skat
pip install -U skat
skat init
skat start
```

> 🧪 **Próbujesz wersji v1.4.0 beta?** PyPI normalizuje `1.4.0-beta` do `1.4.0b0`, więc `pip install -U skat` pozostanie na najnowszej wersji stabilnej. Włącz pre-release za pomocą jednego z:
>
> ```bash
> pip install --pre -U skat      # najnowsze pre-release
> pip install -U skat==1.4.0b0   # przypnij dokładnie do v1.4.0-beta
> ```

`skat init` zapisuje konfigurację pod `data/user/settings/` w katalogu, w którym to uruchamiasz. Pyta o:

- Port backendu, domyślnie `8001`
- Port frontendu, domyślnie `3782`
- Powiązanie dostawcy LLM, base URL, klucz API oraz nazwę modelu
- Opcjonalnego dostawcę embeddingów dla Knowledge Base / RAG

Po `skat start` otwórz adres frontendu wypisany w terminalu. Z domyślnymi portami jest to [http://127.0.0.1:3782](http://127.0.0.1:3782). Jeśli zmieniłeś `frontend_port` podczas `skat init` lub później edytowałeś `data/user/settings/system.json`, użyj tego skonfigurowanego portu.

Pozostaw terminal `skat start` otwarty. Naciśnij `Ctrl+C` w tym terminalu, aby zatrzymać backend i frontend.

Uwagi:

- `skat start` uruchamia razem backend FastAPI oraz spakowany frontend Next.js.
- Spakowana aplikacja webowa nie wymaga `git clone` ani `npm install`, ale wciąż potrzebuje lokalnego runtime Node.js 20+ do uruchomienia spakowanego serwera standalone Next.js.
- Jeśli świadomie pominiesz `skat init` dla szybkiego testu, aplikacja startuje z bezpiecznymi domyślnymi portami i pustymi ustawieniami modeli; skonfiguruj modele później w **Settings → Models**.

### Opcja 2 — Instalacja ze źródeł

Użyj tej opcji, gdy rozwijasz Skat lub chcesz uruchomić bezpośrednio z checkoutu.
Użyj Python 3.11+ oraz Node.js 22 LTS dla najbliższego dopasowania do CI i Dockera.

**1. Sklonuj repozytorium**

```bash
git clone https://github.com/ldcr6/Skat.git
cd Skat
```

**2. Utwórz środowisko Python**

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

**3. Zainstaluj lokalny pakiet i zależności frontendu**

```bash
python -m pip install -e .
cd web
npm ci --legacy-peer-deps
cd ..
```

Jeśli celowo zmieniasz zależności frontendu, użyj `npm install --legacy-peer-deps`,
aby odświeżyć `web/package-lock.json`, a następnie zatwierdź zarówno `web/package.json`,
jak i `web/package-lock.json`.

**4. Skonfiguruj i uruchom**

```bash
skat init
skat start
```

Instalacje ze źródeł używają lokalnego katalogu `web/` dla frontendu i uruchamiają go
w trybie deweloperskim Next.js. Pozostaw terminal `skat start` otwarty podczas
korzystania z aplikacji. Są one celowo przyjazne dla deweloperów i nie zapisują konfiguracji do
`.env`; edytuj `data/user/settings/*.json` lub użyj strony Web Settings.

Jeśli `skat start` zgłosi istniejący frontend, który nie odpowiada, zatrzymaj
PID wypisany w komunikacie. Jeśli żaden proces Next.js nie działa, usuń
przestarzałe pliki blokady i uruchom ponownie:

```bash
rm -f web/.next/dev/lock web/.next/lock
skat start
```

Przydatne dodatki deweloperskie:

```bash
pip install -e ".[dev]"             # narzędzia tests/lint
pip install -e ".[tutorbot]"        # silnik TutorBot + SDK kanałów
pip install -e ".[matrix]"          # kanał Matrix bez E2EE/libolm
pip install -e ".[matrix-e2e]"      # Matrix E2EE; wymaga libolm
pip install -e ".[math-animator]"   # dodatek Manim; wymaga LaTeX/ffmpeg/bibliotek systemowych
```

### Opcja 3 — Docker

Użyj tej opcji, gdy chcesz mieć pełną aplikację webową w jednym kontenerze. Obrazy są publikowane do GitHub Container Registry:

- `ghcr.io/ldcr6/skat:latest` — stabilne wydanie
- `ghcr.io/ldcr6/skat:pre` — pre-release, gdy dostępne

```bash
docker pull ghcr.io/ldcr6/skat:latest
docker run --rm --name skat \
  -p 127.0.0.1:3782:3782 \
  -p 127.0.0.1:8001:8001 \
  -v skat-data:/app/data \
  ghcr.io/ldcr6/skat:latest
```

Następnie otwórz [http://127.0.0.1:3782](http://127.0.0.1:3782). Konfiguracja, klucze API, logi, pliki workspace, pamięć oraz bazy wiedzy są przechowywane w wolumenie `skat-data` pod `/app/data`.

Kontener automatycznie tworzy `/app/data/user/settings/*.json` przy pierwszym starcie. Możesz konfigurować dostawców modeli bezpośrednio na stronie Web Settings bez ręcznego przygotowywania lokalnych plików JSON.

Aby użyć innych portów hosta, zmień lewą stronę mapowań `-p`. Na przykład `-p 127.0.0.1:8088:3782` udostępnia UI webowe pod `http://127.0.0.1:8088`, podczas gdy kontener wciąż nasłuchuje na `3782`. Jeśli zmienisz porty po stronie kontenera w `/app/data/user/settings/system.json`, zrestartuj kontener i dopasuj prawą stronę każdego mapowania `-p host:container` do skonfigurowanego portu kontenera.

#### Łączenie z Ollama lub innymi usługami hosta

Wewnątrz kontenera Docker `localhost` odnosi się do samego kontenera, a nie do Twojej maszyny hosta. Jeśli uruchamiasz Ollama, LM Studio, llama.cpp, vLLM lub inną usługę modelu na hoście, użyj jednego z poniższych podejść.

Opcja A — bramka hosta, zalecana dla normalnych uruchomień Docker:

```bash
docker run --rm --name skat \
  -p 127.0.0.1:3782:3782 \
  -p 127.0.0.1:8001:8001 \
  --add-host=host.docker.internal:host-gateway \
  -v skat-data:/app/data \
  ghcr.io/ldcr6/skat:latest
```

Następnie w **Skat Settings → Models** ustaw Base URL dostawcy na `host.docker.internal`:

- Endpoint LLM Ollama: `http://host.docker.internal:11434/v1`
- Endpoint embeddingów Ollama: `http://host.docker.internal:11434/api/embed`
- LM Studio: `http://host.docker.internal:1234/v1`
- llama.cpp: `http://host.docker.internal:8080/v1`

W Docker Desktop dla macOS/Windows `host.docker.internal` jest zwykle dostępny nawet bez `--add-host`. W Linuksie flaga `--add-host=host.docker.internal:host-gateway` jest przenośnym sposobem utworzenia tej nazwy hosta na nowoczesnym Docker Engine.

Opcja B — sieć hosta, tylko Linux:

```bash
docker run --network=host \
  -v skat-data:/app/data \
  ghcr.io/ldcr6/skat:latest
```

W trybie sieci hosta mapowanie `-p` nie jest potrzebne. Kontener współdzieli sieć hosta bezpośrednio, więc otwórz domyślnie [http://127.0.0.1:3782](http://127.0.0.1:3782) lub `frontend_port` skonfigurowany w `/app/data/user/settings/system.json`. W tym trybie usługi hosta są zwykle osiągalne pod normalnymi URL-ami localhost, takimi jak `http://127.0.0.1:11434/v1`. Sieć hosta wystawia porty kontenera bezpośrednio na hoście i może powodować konflikty z istniejącymi usługami.

Aby uruchomić w tle, dodaj `-d` i śledź logi po nazwie:

```bash
docker run -d --name skat \
  -p 127.0.0.1:3782:3782 \
  -p 127.0.0.1:8001:8001 \
  -v skat-data:/app/data \
  ghcr.io/ldcr6/skat:latest
docker logs -f skat
```

Aby zatrzymać uruchomienie Docker pierwszoplanowe, naciśnij `Ctrl+C`. Jeśli użyłeś nazwanego, odłączonego
kontenera powyżej, uruchom `docker stop skat`. Przed uruchomieniem kolejnego kontenera
o tej samej nazwie usuń zatrzymany za pomocą `docker rm skat`; wolumen
`skat-data` zachowuje Twoje ustawienia i workspace.

### Opcja 4 — Tylko CLI

Użyj tej opcji, gdy nie potrzebujesz Web UI. Pakiet CLI-only instaluje się
z lokalnego checkoutu źródeł zamiast z PyPI.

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

`skat init --cli` używa tego samego układu `data/user/settings/` co pełna aplikacja, ale zmienia zachowanie kreatora:

- Pomija pytania o porty backend/frontend, ponieważ użycie CLI-only nie uruchamia aplikacji webowej.
- Nadal zapisuje domyślne `system.json`, `auth.json`, `integrations.json`, `model_catalog.json`, `main.yaml` oraz `agents.yaml`, aby układ runtime był kompletny.
- Nadal pyta o aktywnego dostawcę LLM oraz model.
- Pyta, czy skonfigurować embeddingi, ale domyślna odpowiedź to `No`; wybierz `Yes`, jeśli planujesz używać `skat kb ...` lub narzędzi RAG.

Częste komendy CLI:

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

Lokalna instalacja `skat-cli` nie dostarcza zasobów webowych ani zależności serwera.
Pozostaw checkout źródeł w pobliżu, ponieważ instalacja editable wskazuje na niego. Jeśli
później zechcesz aplikację webową, podążaj za Opcją 2 w tym samym checkoutcie albo odinstaluj
lokalny pakiet CLI, zainstaluj pełny pakiet PyPI za pomocą `pip install -U
skat`, uruchom `skat init`, jeśli chcesz dodać porty webowe, a następnie uruchom
`skat start` z tej samej przestrzeni roboczej.

### Referencja konfiguracji

Strona Web Settings jest zalecanym edytorem, ale pliki to zwykły JSON/YAML i można nimi zarządzać bezpośrednio:

| Plik | Cel |
|:---|:---|
| `data/user/settings/model_catalog.json` | Profile dostawców LLM, embeddingów i wyszukiwania; klucze API; aktywne modele |
| `data/user/settings/system.json` | Porty backend/frontend, publiczny API base, CORS, weryfikacja SSL, katalog załączników |
| `data/user/settings/auth.json` | Opcjonalny przełącznik auth, nazwa użytkownika, hash hasła, ustawienia tokenów/cookies |
| `data/user/settings/integrations.json` | Opcjonalne ustawienia PocketBase i integracji sidecar |
| `data/user/settings/interface.json` | Preferencje języka UI / motywu / paska bocznego |
| `data/user/settings/main.yaml` | Domyślne zachowanie runtime i wstrzykiwanie ścieżek |
| `data/user/settings/agents.yaml` | Ustawienia temperatury i tokenów capability/tool |

Minimalna konfiguracja modelu może być wykonana w przeglądarce: otwórz **Settings → Models**, dodaj profil LLM, ustaw Base URL / klucz API / nazwę modelu i zapisz. Dodaj profil embeddingów tylko jeśli planujesz korzystać z funkcji Knowledge Base / RAG.

<a id="explore-skat"></a>
## 📖 Odkrywaj Skat

<div align="center">
<img src="../../assets/figs/skat-architecture.png" alt="Skat Architecture" width="800">
</div>

Refaktor v1.4.0-beta reorganizuje Skat wokół **pięciu głównych powierzchni** — Chat, Co-Writer, Book, Knowledge, Space — plus **trójwarstwowa Memory**, która leży pod nimi wszystkimi, oraz zunifikowany workbench **Settings**, który eksponuje każde pokrętło. Capabilities (Solve / Quiz / Research / Visualize) i narzędzia (RAG, web, code, reason, brainstorm, paper search, `ask_user`, `web_fetch`, `write_note`, `list_notebook`, `github_query`) komponują się swobodnie na wierzchu.

### 💬 Chat — Zunifikowana inteligentna przestrzeń robocza

<div align="center">
<img src="../../assets/figs/dt-chat.png" alt="Chat Workspace" width="800">
</div>

Jeden wątek, pięć trybów, dowolne narzędzie. Wybór capability mieszka w okienku tworzenia wiadomości; ta sama sesja, baza wiedzy, załączniki i odniesienia podróżują z Tobą pomiędzy trybami — przełącz się z luźnego pytania w wieloagentowe rozwiązywanie, w quiz, w pełny raport badawczy, bez utraty kontekstu.

| Tryb | Co robi | Zbudowany na |
|:---|:---|:---|
| **Chat** | Elastyczna rozmowa z dowolnym narzędziem; wybierz z RAG, wyszukiwania webowego, wykonania kodu, głębokiego rozumowania, brainstormingu, wyszukiwania artykułów, analizy GeoGebra. | RAG zasilany przez LlamaIndex + rejestr narzędzi |
| **Solve** | Wieloetapowy plan → zbadaj → rozwiąż → zweryfikuj, z precyzyjnymi cytatami źródeł. | Silnik agentowy (`deep_solve`) |
| **Quiz** | Auto-walidowane generowanie pytań ugruntowane w Twoim KB; tworzy okienko follow-up dla każdego pytania. | Silnik agentowy (`deep_question`) |
| **Research** | Dekomponuje temat na podtematy, wysyła równoległych agentów po RAG / web / arXiv i tworzy raport z cytatami z iteracyjnymi rewizjami w trybie append. | Przebudowany `pipeline.py` (~45% mniejszy, cytaty + iteracyjne raportowanie zachowane) |
| **Visualize** | Generuje diagramy SVG, wykresy Chart.js, grafy Mermaid, interaktywne strony HTML **lub** filmy / storyboardy Manim — analizator wybiera odpowiedni `render_type`. | Potok Visualize (włączony Animator) |

**Nowe narzędzia czatu** dostarczone z refaktorem: `ask_user` (zadaje ustrukturyzowane pytanie wyjaśniające w połowie tury), `web_fetch` (pobiera konkretny URL do kontekstu), `write_note` / `list_notebook` (zapisuje i listuje rekordy notatników z powierzchni czatu) oraz `github_query` (wyszukiwanie issue / PR / repo). Narzędzia pozostają **oddzielone od przepływów pracy** — każdy tryb pozwala włączać lub wyłączać narzędzia per tura.

Sesja przenosi również **skumulowany inwentarz źródeł** pomiędzy turami, więc cytaty z wcześniejszych trafień RAG / web pozostają możliwe do ponownego użycia później w tej samej rozmowie.

### ✍️ Co-Writer — Wielodokumentowa przestrzeń pisania AI

<div align="center">
<img src="../../assets/figs/dt-cowriter.png" alt="Co-Writer" width="800">
</div>

Co-Writer to workbench Markdown z widokiem podzielonym (surowy edytor po lewej, podgląd na żywo po prawej) dla notatek, raportów, samouczków i wersji roboczych wspomaganych AI. Każdy dokument żyje we własnej przestrzeni roboczej z autozapisem, pobieralnym Markdown i jednym kliknięciem **Save to Notebook**.

Zaznacz dowolny tekst i wybierz **Rewrite**, **Expand** lub **Shorten** — każda akcja działa jako śledzona edycja agenta, która może opcjonalnie czerpać z bazy wiedzy lub sieci. Co-Writer renderuje standardowy Markdown / CommonMark / GFM (tabele, kod, matematyka, diagramy przepływu, diagramy sekwencji), wspiera furtkę tagów HTML (`<sub>`, `<sup>`, `<abbr>`, `<mark>`) i zawiera szablon startowy dostrojony do dokumentów produktowych Skat i notatek do nauki.

### 📖 Book Engine — Interaktywne „żywe książki”

<div align="center">
<img src="../../assets/figs/dt-book.png" alt="Book Engine" width="800">
</div>

Daj Skat temat, wskaż mu Twoją bazę wiedzy, a wyprodukuje strukturalną, interaktywną książkę — nie statyczny eksport, lecz żywy dokument, który możesz czytać, samodzielnie odpytywać i omawiać w kontekście.

Za kulisami potok wieloagentowy zajmuje się ciężką robotą: proponowaniem konspektu, pobieraniem odpowiednich źródeł z Twojego KB, syntezą drzewa rozdziałów, planowaniem każdej strony i kompilowaniem każdego bloku. Ty pozostajesz w kontroli — przejrzyj propozycję, zmień kolejność rozdziałów i rozmawiaj obok dowolnej strony.

Strony są składane z 13 typów bloków — tekst, callout, quiz, fiszki, kod, rysunek, deep dive, animacja, demo interaktywne (teraz włącznie z **GeoGebra viewer**), oś czasu, graf pojęć, sekcja i notatka użytkownika — każdy renderowany ze swoim własnym komponentem interaktywnym. Strony książki są oznaczone odciskami palców względem ich źródłowego KB; `skat book health` raportuje dryf, a `skat book refresh-fingerprints` czyści przestarzałe strony, gdy źródła się zmieniają.

### 📚 Knowledge Bases — Biblioteki dokumentów gotowe dla RAG

<div align="center">
<img src="../../assets/figs/dt-kb.png" alt="Knowledge Bases" width="800">
</div>

Dedykowana przestrzeń robocza dla kolekcji dokumentów zasilających RAG. Każda baza wiedzy ma cztery zakładki:

- **Files** — Przeglądaj przesłane źródła, podglądaj PDF-y inline i zobacz rozmiar / status per plik.
- **Add documents** — Wrzucaj PDF-y, pliki Office (DOCX / XLSX / PPTX), Markdown, zwykły tekst oraz szeroki zakres typów plików kodu / danych. Dokumenty są automatycznie kierowane przez odpowiedni ekstraktor.
- **Index versions** — Każde (ponowne) indeksowanie to śledzona wersja. Cofnij się do wcześniejszego indeksu, porównaj modele embeddingów lub zbadaj statystyki chunkingu bez utraty poprzedniej kompilacji.
- **Settings** — Wybierz dostawcę / model embeddingów, parametry chunkingu oraz reranker dla KB. Domyślne wartości są dziedziczone z Twoich globalnych profili LLM i embeddingów.

Indeksowanie zbudowane jest na **LlamaIndex** end-to-end (poprzedni podział na dwa potoki został skonsolidowany w refaktorze v1.4), z bezpieczną ponowną indeksacją, wykrywaniem niedopasowania embeddingów i odporną obsługą uszkodzonych zapisanych wektorów.

### 🌐 Space — Twoja osobista biblioteka nauki

<div align="center">
<img src="../../assets/figs/dt-space.png" alt="Space" width="800">
</div>

Space jest odpowiednikiem **odczyt / przegląd** dla aktywnych powierzchni. Tam, gdzie Chat / Co-Writer / Book są miejscem, gdzie *produkujesz*, Space jest miejscem, gdzie wszystko, co produkujesz, mieszka, przeszukiwalne i odtwarzalne.

- **Chat History** — Każda rozmowa we wszystkich trybach, ze zmianą nazwy tytułu, usuwaniem i wznawianiem; usuwanie poszczególnych tur jest wspierane w każdym punkcie wejścia.
- **Notebooks** — Zapisuj wyjścia z Chat, Research i Co-Writer w skategoryzowanych, oznaczonych kolorem notatnikach; każdy rekord linkuje z powrotem do źródłowej sesji i powierzchni.
- **Question Bank** — Każde auto-generowane pytanie quizowe, możliwe do dodania do zakładek i wzmiankowania @-em w czacie, aby rozumować nad przeszłą wydajnością.
- **Skills** — Pliki `SKILL.md` tworzone przez użytkownika, które definiują persony nauczania (nazwa, opis, wyzwalacze, treść). Gdy aktywne, skill jest wstrzykiwany w system prompt czatu — zamieniając Skat w sokratejskiego tutora, asystenta badawczego lub dowolną rolę, którą zaprojektujesz.

### 🧠 Memory — Architektura trójwarstwowa

<div align="center">
<img src="../../assets/figs/dt-memory.png" alt="Memory Workbench" width="800">
</div>

Memory Skat jest teraz **trójwarstwowym potokiem** z inspektowalnym workbenchem pod `/memory`. Dwuplikowy model v1 `SUMMARY.md` / `PROFILE.md` zniknął; wszystko jest migrowane do nowego układu przy pierwszym starcie.

| Warstwa | Rola | Magazyn |
|:---|:---|:---|
| **L1 · Lustro przestrzeni roboczej** (LIVE) | Append-only ślad każdej interakcji, per powierzchnia, per dzień. Bezstratny zapis tego, co rzeczywiście się wydarzyło. | `trace/<surface>/<YYYY-MM-DD>.jsonl` |
| **L2 · Podsumowania per powierzchnia** (CURATED) | Fakty specyficzne dla powierzchni wyekstrahowane przez konsolidator. Każdy fakt niesie cytaty przypisów z powrotem do śladów L1. Wspiera per-doc **Update / Audit / Dedup**. | `L2/<surface>.md` |
| **L3 · Wiedza międzypowierzchniowa** (SYNTHESIS) | Synteza międzypowierzchniowa: Twój `profile`, oś czasu `recent`, `scope` wiedzy oraz `preferences`. Hedgowane stwierdzenia, każde poparte dowodem L2. | `L3/<recent\|profile\|scope\|preferences>.md` |

Siedem powierzchni zasila potok: **chat, notebook, quiz, kb, book, tutorbot, cowriter**. Konsolidator jest sterowany przez LLM i działa asynchronicznie (`POST /memory/runs/start`) — możesz odpalić go z workbencha, obserwować propagację L1 → L2 → L3 i edytować dowolną warstwę ręcznie.

<div align="center">
<img src="../../assets/figs/dt-memgraph.png" alt="Memory Graph" width="800">
</div>

**Memory Graph** (`/memory/graph`) renderuje wszystkie trzy warstwy naraz: synteza L3 w centrum, fakty L2 w środkowym pierścieniu, ślady L1 na zewnątrz, pogrupowane według powierzchni. Najedź na dowolny węzeł, aby zobaczyć podgląd inline; kliknij, aby zablokować podświetlenie i prześledzić referencje L3 → L2 → L1 do wewnątrz, aby móc audytować, *dlaczego* Skat „wie” coś o Tobie.

### ⚙️ Settings — Zunifikowane centrum kontroli

<div align="center">
<img src="../../assets/figs/dt-settings.png" alt="Settings" width="800">
</div>

Powierzchnia ustawień została zunifikowana w v1.4 i podzielona według trosk, z modelem draft / **Apply**, więc zmiany są atomowe i można je cofnąć przed zapisem:

- **Appearance** — Język UI i motyw (Cream, Snow, Dark, Glass).
- **Status** — Sonda zdrowia na żywo dla LLM, embeddingów, wyszukiwania i backendów magazynu.
- **LLM**, **Embedding**, **Search** — Katalog dostawców, base URL-e, klucze API i wybór aktywnego modelu. Aktywne modele są wybierane z katalogu, więc każda powierzchnia pozostaje w synchronizacji.
- **Capabilities** — Tunable per-capability (chunking, budżet LLM, polityki dedup i referencji, max iteracji) dla Chat, Solve, Quiz, Research, Visualize oraz Co-Writer. Wsparte przez zunifikowaną kopertę `emit_capability_result` oraz wspólny `UsageTracker`, który eksponuje koszt per wywołanie.
- **Memory** — Przełącz uruchomienia konsolidatora, skonfiguruj rytm i budżet oraz wejdź do workbencha pamięci.
- **MCP servers** — Zarejestruj zewnętrzne serwery Model Context Protocol; ich narzędzia są eksponowane obok wbudowanych.
- **Tools** — Zbadaj każde wbudowane narzędzie, jego parametry, status (włączone / wkrótce) oraz tłumaczenia statusu i18n.

Launcher „Tour” prowadzi nowych użytkowników przez stronę, a każda capability dostarcza kanoniczny `capabilities/prompts/{en,zh}/<name>.yaml`, więc komunikaty statusu pozostają spójne zarówno w języku angielskim, jak i 中文.

---

<a id="tutorbot"></a>
### 🦞 TutorBot — Trwałe, autonomiczne AI-korepetytorzy

<div align="center">
<img src="../../assets/figs/tutorbot-architecture.png" alt="TutorBot Architecture" width="800">
</div>

TutorBot to nie chatbot — to **trwały, wieloinstancyjny agent** zbudowany na [nanobot](https://github.com/ldcr6/nanobot). Każdy TutorBot uruchamia własną pętlę agenta z niezależną przestrzenią roboczą, pamięcią i osobowością. Utwórz sokratejskiego korepetytora matematyki, cierpliwego trenera pisania i rygorystycznego doradcę badawczego — wszyscy działający jednocześnie, każdy ewoluujący z Tobą.

<div align="center">
<img src="../../assets/figs/dt-tutorbot.png" alt="TutorBot Agents" width="800">
</div>

- **Soul Templates** — Definiuj osobowość, ton i filozofię nauczania Twojego tutora poprzez edytowalne pliki Soul. Wybierz spośród wbudowanych archetypów (sokratejski, motywujący, rygorystyczny) lub stwórz własne — Soul kształtuje każdą odpowiedź.
- **Niezależny workspace** — Każdy bot ma własny katalog z oddzielną pamięcią, sesjami, Skills i konfiguracją — w pełni izolowany, ale zdolny do dostępu do współdzielonej warstwy wiedzy Skat.
- **Proaktywny Heartbeat** — Boty nie tylko odpowiadają — inicjują. Wbudowany system Heartbeat umożliwia powtarzające się przypomnienia o nauce, przypomnienia o powtórkach i zaplanowane zadania. Twój tutor pojawia się nawet wtedy, gdy Ty nie.
- **Pełny dostęp do narzędzi** — Każdy bot sięga do kompletnego zestawu narzędzi Skat: pobieranie RAG, wykonanie kodu, wyszukiwanie webowe, wyszukiwanie artykułów akademickich, głębokie rozumowanie i brainstorming.
- **Uczenie się Skills** — Naucz Twojego bota nowych zdolności, dodając pliki Skill do jego workspace. W miarę jak Twoje potrzeby się rozwijają, rozwijają się też możliwości Twojego tutora.
- **Obecność wielokanałowa** — Połącz boty z Telegramem, Discordem, Slackiem, Feishu, WeChat Work, DingTalk, Matrix, QQ, WhatsApp, Emailem i więcej. Twój tutor spotyka Cię tam, gdzie jesteś.
- **Zespół i Sub-Agenci** — Twórz sub-agentów w tle lub orkiestruj zespoły wieloagentowe w obrębie pojedynczego bota dla złożonych, długo działających zadań.

```bash
skat bot create math-tutor --persona "Socratic math teacher who uses probing questions"
skat bot create writing-coach --persona "Patient, detail-oriented writing mentor"
skat bot list                  # Zobacz wszystkich aktywnych tutorów
```

---

<a id="skat-cli"></a>
### ⌨️ Skat CLI — Interfejs natywny dla agentów

<div align="center">
<img src="../../assets/figs/cli-architecture.png" alt="Skat CLI Architecture" width="800">
</div>

Skat jest w pełni natywny dla CLI. Każda capability, baza wiedzy, sesja, memory i TutorBot są dostępne jednym poleceniem — bez konieczności przeglądarki. CLI służy zarówno ludziom (z bogatym renderingiem terminalowym), jak i agentom AI (z ustrukturyzowanym wyjściem JSON).

Przekaż [`SKILL.md`](../../SKILL.md) z katalogu głównego projektu dowolnemu agentowi używającemu narzędzi ([nanobot](https://github.com/ldcr6/nanobot) lub dowolny LLM z dostępem do narzędzi), a będzie mógł konfigurować i obsługiwać Skat autonomicznie.

**Wykonanie jednorazowe** — Uruchom dowolną capability bezpośrednio z terminala:

```bash
skat run chat "Explain the Fourier transform" -t rag --kb textbook
skat run deep_solve "Prove that √2 is irrational" -t reason
skat run deep_question "Linear algebra" --config num_questions=5
skat run deep_research "Attention mechanisms in transformers"
skat run visualize "Draw the architecture of a transformer"
```

**Interaktywny REPL** — Trwała sesja czatu z przełączaniem trybów na żywo:

```bash
skat chat --capability deep_solve --kb my-kb
# Wewnątrz REPL: /cap, /tool, /kb, /history, /notebook, /config aby przełączać w locie
```

**Cykl życia bazy wiedzy** — Buduj, odpytuj i zarządzaj kolekcjami gotowymi dla RAG w całości z terminala:

```bash
skat kb create my-kb --doc textbook.pdf       # Utwórz z dokumentu
skat kb add my-kb --docs-dir ./papers/         # Dodaj folder artykułów
skat kb search my-kb "gradient descent"        # Szukaj bezpośrednio
skat kb set-default my-kb                      # Ustaw jako domyślną dla wszystkich poleceń
```

**Tryb podwójnego wyjścia** — Bogaty rendering dla ludzi, ustrukturyzowany JSON dla potoków:

```bash
skat run chat "Summarize chapter 3" -f rich    # Kolorowe, sformatowane wyjście
skat run chat "Summarize chapter 3" -f json    # Zdarzenia JSON oddzielone liniami
```

**Ciągłość sesji** — Wznów dowolną rozmowę dokładnie tam, gdzie ją zostawiłeś:

```bash
skat session list                              # Lista wszystkich sesji
skat session open <id>                         # Wznów w REPL
```

<details>
<summary><b>Pełna referencja poleceń CLI</b></summary>

**Najwyższy poziom**

| Polecenie | Opis |
|:---|:---|
| `skat run <capability> <message>` | Uruchom dowolną capability w jednej turze (`chat`, `deep_solve`, `deep_question`, `deep_research`, `math_animator`, `visualize`) |
| `skat chat` | Interaktywny REPL z opcjonalnym `--capability`, `--tool`, `--kb`, `--language` |
| `skat serve` | Uruchom serwer API Skat |

**`skat bot`**

| Polecenie | Opis |
|:---|:---|
| `skat bot list` | Lista wszystkich instancji TutorBot |
| `skat bot create <id>` | Utwórz i uruchom nowego bota (`--name`, `--persona`, `--model`) |
| `skat bot start <id>` | Uruchom bota |
| `skat bot stop <id>` | Zatrzymaj bota |

**`skat kb`**

| Polecenie | Opis |
|:---|:---|
| `skat kb list` | Lista wszystkich baz wiedzy |
| `skat kb info <name>` | Pokaż szczegóły bazy wiedzy |
| `skat kb create <name>` | Utwórz z dokumentów (`--doc`, `--docs-dir`) |
| `skat kb add <name>` | Dodawaj dokumenty przyrostowo |
| `skat kb search <name> <query>` | Przeszukaj bazę wiedzy |
| `skat kb set-default <name>` | Ustaw jako domyślną KB |
| `skat kb delete <name>` | Usuń bazę wiedzy (`--force`) |

**`skat memory`**

| Polecenie | Opis |
|:---|:---|
| `skat memory show [file]` | Wyświetl pamięć (`summary`, `profile` lub `all`) |
| `skat memory clear [file]` | Wyczyść pamięć (`--force`) |

**`skat session`**

| Polecenie | Opis |
|:---|:---|
| `skat session list` | Lista sesji (`--limit`) |
| `skat session show <id>` | Wyświetl wiadomości sesji |
| `skat session open <id>` | Wznów sesję w REPL |
| `skat session rename <id>` | Zmień nazwę sesji (`--title`) |
| `skat session delete <id>` | Usuń sesję |

**`skat notebook`**

| Polecenie | Opis |
|:---|:---|
| `skat notebook list` | Lista notatników |
| `skat notebook create <name>` | Utwórz notatnik (`--description`) |
| `skat notebook show <id>` | Wyświetl rekordy notatnika |
| `skat notebook add-md <id> <path>` | Importuj markdown jako rekord |
| `skat notebook replace-md <id> <rec> <path>` | Zastąp rekord markdown |
| `skat notebook remove-record <id> <rec>` | Usuń rekord |

**`skat book`**

| Polecenie | Opis |
|:---|:---|
| `skat book list` | Lista wszystkich książek w workspace |
| `skat book health <book_id>` | Sprawdź dryf KB i zdrowie książki |
| `skat book refresh-fingerprints <book_id>` | Odśwież odciski palców KB i wyczyść przestarzałe strony |

**`skat config` / `plugin` / `provider`**

| Polecenie | Opis |
|:---|:---|
| `skat config show` | Wypisz podsumowanie bieżącej konfiguracji |
| `skat plugin list` | Lista zarejestrowanych narzędzi i capabilities |
| `skat plugin info <name>` | Pokaż szczegóły narzędzia lub capability |
| `skat provider login <provider>` | Auth dostawcy (`openai-codex` logowanie OAuth; `github-copilot` waliduje istniejącą sesję auth Copilot) |

</details>

---

<a id="multi-user"></a>
### 👥 Multi-User — Współdzielone wdrożenia z przestrzeniami roboczymi per użytkownik

<div align="center">
<img src="../../assets/figs/dt-multi-user.png" alt="Multi-User" width="800">
</div>

Włącz uwierzytelnianie, a Skat zamienia się we wdrożenie multi-tenant z **izolowanymi przestrzeniami roboczymi per użytkownik** oraz **zasobami kurowanymi przez administratora**. Pierwsza osoba, która się rejestruje, staje się administratorem i konfiguruje modele, klucze API i bazy wiedzy w imieniu wszystkich pozostałych. Kolejne konta są tworzone przez administratora (tylko z zaproszenia), każde dostaje własne ograniczone czaty / pamięć / notatniki / bazy wiedzy i widzi tylko LLM-y, KB i Skills, które administrator im przypisał.

**Szybki start (5 kroków):**

```bash
# 1. Włącz auth w data/user/settings/auth.json:
#    {"enabled": true, "token_expire_hours": 24, "cookie_secure": false}

# 2. Zrestartuj stack webowy.
skat start

# 3. Otwórz http://localhost:3782/register i utwórz pierwsze konto.
#    Pierwsza rejestracja jest jedyną publiczną; ten użytkownik staje się
#    administratorem, a endpoint /register jest automatycznie zamykany.

# 4. Jako administrator przejdź do /admin/users → "Add user", aby
#    udostępnić konta zespołowi.

# 5. Dla każdego użytkownika kliknij ikonę suwaka → przypisz profile LLM,
#    bazy wiedzy i Skills. Zapisz. Użytkownik może już się zalogować i pracować.
```

**Co widzi administrator:**

- **Pełna strona Settings** pod `/settings` — zarządzaj dostawcami LLM / embeddingów / wyszukiwania, kluczami API, katalogami modeli oraz runtime „Apply”.
- **Zarządzanie użytkownikami** pod `/admin/users` — twórz, awansuj, degraduj i usuwaj konta. Publiczny endpoint `/register` jest automatycznie zamykany, gdy istnieje pierwszy administrator; dalsze konta przechodzą przez `POST /api/v1/auth/users` (tylko admin).
- **Edytor grantów** — dla każdego nieadminowego użytkownika wybierz profile modeli, bazy wiedzy i Skills, których może używać. Granty niosą **tylko logiczne ID**; klucze API nigdy nie przekraczają granicy grantu.
- **Ścieżka audytu** — każda zmiana grantu i dostęp do przypisanego zasobu są dopisywane do `multi-user/_system/audit/usage.jsonl`.

**Co dostają zwykli użytkownicy:**

- **Izolowana przestrzeń robocza** pod `multi-user/<uid>/` — własna historia czatu (`chat_history.db`), pamięć (`SUMMARY.md` / `PROFILE.md`), notatniki i osobiste bazy wiedzy. Domyślnie nic nie jest współdzielone.
- **Dostęp tylko do odczytu** do baz wiedzy i Skills przypisanych przez admina, eksponowane inline obok ich własnych zasobów z odznaką „Assigned by admin”.
- **Zredagowana strona Settings** — tylko motyw, język i podsumowanie przyznanych modeli. Klucze API, base URL-e i endpointy dostawców nigdy nie są zwracane dla żądań nieadministratora.
- **Ograniczone LLM** — tury czatu są kierowane przez model przypisany przez admina. Jeśli żaden LLM nie jest przyznany, tura jest odrzucana z góry (żadnego cichego fallbacku do kluczy admina).

**Układ przestrzeni roboczej:**

```
multi-user/
├── _system/
│   ├── auth/users.json          # Zhashowane dane uwierzytelniające, role
│   ├── auth/auth_secret         # Sekret podpisujący JWT (auto-generowany)
│   ├── grants/<uid>.json        # Granty zasobów per użytkownik (zarządzane przez admina)
│   └── audit/usage.jsonl        # Ścieżka audytu
└── <uid>/
    ├── user/
    │   ├── chat_history.db
    │   ├── settings/interface.json
    │   └── workspace/{chat,co-writer,book,...}
    ├── memory/{SUMMARY.md,PROFILE.md}
    └── knowledge_bases/...
```

**Referencja konfiguracji:**

| Ustawienie | Wymagane | Opis |
|:---|:---|:---|
| `data/user/settings/auth.json: enabled` | Tak | Ustaw na `true`, aby włączyć auth multi-user. Domyślnie `false` (tryb single-user — wszędzie ścieżki admina). |
| `multi-user/_system/auth/auth_secret` | Zalecane | Sekret podpisujący JWT. Auto-generowany przy pierwszym uwierzytelnionym starcie, jeśli brak. |
| `data/user/settings/auth.json: token_expire_hours` | Nie | Czas życia JWT; domyślnie `24`. |
| `data/user/settings/auth.json: username/password_hash` | Nie | Opcjonalne dane startowe headless single-user. Pozostaw puste, gdy używasz rejestracji przez przeglądarkę. |
| `data/user/settings/system.json` | Nie | `skat start` wyprowadza flagi auth frontendu oraz API base z ustawień runtime. |

> ⚠️ **Tryb PocketBase (ustawiony `integrations.pocketbase_url`) jest tylko single-user.** Domyślny schemat PocketBase nie ma pola `role` w `users` (każde logowanie rozstrzyga się jako `role=user`, nie można utworzyć admina), a zapytania `sessions` / `messages` / `turns` nie są filtrowane po `user_id`. Wdrożenia multi-user muszą zachować puste `integrations.pocketbase_url` i używać domyślnego backendu JSON/SQLite.

> ⚠️ **Zalecenie pojedynczego procesu.** Promocja pierwszy-użytkownik-zostaje-adminem jest chroniona w-procesowym `threading.Lock`. Wdrożenia wielo-workerowe powinny aprowizować pierwszego admina offline (start z `auth.json.enabled=false`, zarejestruj admina przez przepływ startowy, następnie ustaw `auth.json.enabled=true`) lub oprzeć magazyn użytkowników na systemie zewnętrznym.

<a id="community"></a>
## 🌐 Społeczność i ekosystem

Skat stoi na ramionach wybitnych projektów open-source:

| Projekt | Rola w Skat |
|:---|:---|
| [**nanobot**](https://github.com/ldcr6/nanobot) | Ultralekki silnik agenta zasilający TutorBot |
| [**LlamaIndex**](https://github.com/run-llama/llama_index) | Kręgosłup potoku RAG i indeksowania dokumentów |
| [**ManimCat**](https://github.com/Wing900/ManimCat) | Generowanie animacji matematycznych sterowane AI dla Math Animator |

**Z ekosystemu ldcr6:**

| [⚡ LightRAG](https://github.com/ldcr6/LightRAG) | [🤖 AutoAgent](https://github.com/ldcr6/AutoAgent) | [🔬 AI-Researcher](https://github.com/ldcr6/AI-Researcher) | [🧬 nanobot](https://github.com/ldcr6/nanobot) |
|:---:|:---:|:---:|:---:|
| Prosty i szybki RAG | Framework agenta bez kodu | Zautomatyzowane badania | Ultralekki agent AI |


## 🤝 Współtworzenie

<div align="center">

Mamy nadzieję, że Skat stanie się prezentem dla społeczności. 🎁

<a href="https://github.com/ldcr6/Skat/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=ldcr6/Skat&max=999" alt="Contributors" />
</a>

</div>

Zobacz [CONTRIBUTING.md](../../CONTRIBUTING.md), aby zapoznać się z wytycznymi dotyczącymi konfiguracji środowiska deweloperskiego, standardów kodu i przepływu pull request.

## ⭐ Historia gwiazdek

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

[⭐ Oznacz nas gwiazdką](https://github.com/ldcr6/Skat/stargazers) · [🐛 Zgłoś błąd](https://github.com/ldcr6/Skat/issues) · [💬 Dyskusje](https://github.com/ldcr6/Skat/discussions)

---

Na licencji [Apache License 2.0](../../LICENSE).

<p>
  <img src="https://visitor-badge.laobi.icu/badge?page_id=ldcr6.Skat&style=for-the-badge&color=00d4ff" alt="Views">
</p>

</div>
