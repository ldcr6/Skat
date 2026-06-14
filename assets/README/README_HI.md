<div align="center">

<img src="../../assets/banner.png" alt="Skat" height="56">

# Skat: एजें�?नेटि�?व्यक्तिग�?शिक्षण


[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Next.js 16](https://img.shields.io/badge/Next.js-16-000000?style=flat-square&logo=next.js&logoColor=white)](https://nextjs.org/)
[![License](https://img.shields.io/badge/License-Apache_2.0-blue?style=flat-square)](../../LICENSE)
[![GitHub release](https://img.shields.io/github/v/release/ldcr6/Skat?style=flat-square&color=brightgreen)](https://github.com/ldcr6/Skat/releases)

[![Discord](https://img.shields.io/badge/Discord-Community-5865F2?style=flat-square&logo=discord&logoColor=white)](https://discord.gg/eRsjPgMU4t)
[![Feishu](https://img.shields.io/badge/Feishu-Group-00D4AA?style=flat-square&logo=feishu&logoColor=white)](../../Communication.md)
[![WeChat](https://img.shields.io/badge/WeChat-Group-07C160?style=flat-square&logo=wechat&logoColor=white)](https://github.com/ldcr6/Skat/issues/78)

[मुख्�?विशेषताएँ](#key-features) · [शुरू करें](#get-started) · [अन्वेषण](#explore-skat) · [TutorBot](#tutorbot) · [CLI](#skat-cli-guide) · [रोडमैप](#roadmap) · [समुदाय](#community)

[🇬🇧 English](../../README.md) · [🇨🇳 中文](README_CN.md) · [🇯🇵 日本語](README_JA.md) · [🇪🇸 Español](README_ES.md) · [🇫🇷 Français](README_FR.md) · [🇸🇦 العربية](README_AR.md) · [🇷🇺 Русский](README_RU.md) · [🇮🇳 हिन्दी](README_HI.md) · [🇵🇹 Português](README_PT.md) · [🇹🇭 ภาษาไทย](README_TH.md) · 🇵🇱 [Polski](README_PL.md)

</div>

---

> 🤝 **हर तर�?का योगदान स्वागत है!** शाखा रणनीति, को�?मानक और शुरुआत के लि�?[Contributing गाइड](../../CONTRIBUTING.md) देखें।

### 📦 रिलीज़












<details>
<summary><b>पुराने रिलीज़ (2 सप्ताह से अधिक पहले)</b></summary>
























</details>

### 📰 समाचार







<a id="key-features"></a>
## �?मुख्�?विशेषताए�?
- **एकीकृ�?चै�?वर्कस्पे�?* �?छह मो�? एक थ्रे�? Chat, Deep Solve, क्विज़, Deep Research, Math Animator और Visualize एक संदर्भ साझा करते हैं।
- **AI Co-Writer** �?मल्टी-दस्तावेज�?Markdown वर्कस्पे�?मे�?AI सह-लेखक: फि�?से लिखे�? विस्ता�? संक्षे�? KB �?वेब।
- **Book Engine** �?संरचित इंटरैक्टिव «जीवं�?पुस्तकें»: मल्टी-एजें�?पाइपलाइन, 13 ब्लॉ�?प्रकार (क्विज़, फ्लैशकार्ड, टाइमलाइन, कॉन्सेप्�?ग्राफ़ आद�?�?- **नॉले�?हब** �?RAG KB, रंगी�?नोटबुक, प्रश्न बैंक, कस्ट�?Skills से शिक्षण शैली�?- **स्थायी मेमोरी** �?प्रगति सारांश �?शिक्षार्थी प्रोफ़ाइ�? TutorBot के सा�?साझा�?- **व्यक्तिग�?TutorBot** �?चैटबॉट नही�? स्वायत्त ट्यूटर, अपना वर्कस्पे�? मेमोरी, व्यक्तित्व, कौशल�?[nanobot](https://github.com/ldcr6/nanobot)�?- **एजें�?नेटि�?CLI** �?क्षमता, KB, सत्र, TutorBot एक कमां�?मे�? Rich �?JSON�?[`SKILL.md`](../../SKILL.md)�?
---

<a id="get-started"></a>
## 🚀 शुरू करें

### पूर्वापेक्षाएँ

शुरू करने से पहले सुनिश्चि�?करें कि ये स्थापि�?है�?

| आवश्यकता | संस्कर�?| जाँच | नो�?|
|:---|:---|:---|:---|
| [Git](https://git-scm.com/) | को�?भी | `git --version` | क्लो�?के लि�?|
| [Python](https://www.python.org/downloads/) | 3.11+ | `python --version` | बैकएंड |
| [Node.js](https://nodejs.org/) | 20.9+ | `node --version` | लोकल वे�?इंस्टॉ�?के लि�?फ्रंटएंड रनटाइम |
| [npm](https://www.npmjs.com/) | Node.js के सा�?बंडल | `npm --version` | Node.js के सा�?इंस्टॉ�?|

कम से कम एक LLM प्रदात�?की **API कुंजी** आवश्यक है (उद�? [OpenAI](https://platform.openai.com/api-keys), [DeepSeek](https://platform.deepseek.com/), [Anthropic](https://console.anthropic.com/))�?सेटअ�?टू�?भरने मे�?मार्गदर्शन देता है�?
### विकल्प A �?सेटअ�?टू�?(अनुशंसित)

**एक इंटरैक्टिव CLI स्क्रिप्�?* ताजे क्लो�?से चलते ऐप तक ले जाती है �?बिना मैनुअल `pip install`, `npm install` या `data/user/settings/*.json` संपादन�?7-चरणी�?गाइडेड प्रवाह मे�?सब कु�?पत�?लगाय�? इंस्टॉ�?�?कॉन्फ़िग�?होता है�?
```bash
git clone https://github.com/ldcr6/Skat.git
cd Skat

# Python वर्चुअ�?वातावर�?(एक चुने�?:
conda create -n skat python=3.11 && conda activate skat   # Anaconda/Miniconda
python -m venv .venv && source .venv/bin/activate                    # macOS/Linux
python -m venv .venv && .venv\Scripts\activate                       # Windows

# टू�?चलाए�?python scripts/start_tour.py
```

विज़ार्ड पूरा होने पर:

```bash
python scripts/start_web.py
```

> **दैनि�?लॉन्�?* �?आमतौ�?पर टू�?एक बार। बा�?मे�?`python scripts/start_web.py` से बैकएंड �?फ्रंटएंड एक सा�?(फ्रं�?URL टर्मिन�?मे�?�?`start_tour.py` तभी दोबारा जब प्रदात�?पोर्�?बदले�?या extra इंस्टॉ�?हों। वे�?**सेटिंग्स** मे�?**Run Tour** से UI हाइलाइ�?वॉकथ्र�?दोहर�?सकते हैं।

<a id="option-b-manual"></a>
### विकल्प B �?मैन्युअल स्थानी�?इंस्टॉ�?
पूर्�?नियंत्रण चाहि�?तो सब कु�?स्वय�?स्थापि�?�?कॉन्फ़िग�?करें�?
**1. निर्भरताएँ स्थापि�?करें**

```bash
git clone https://github.com/ldcr6/Skat.git
cd Skat

# वर्चुअ�?वातावर�?बनाए�?�?सक्रिय करें (विकल्प A जैसा)
conda create -n skat python=3.11 && conda activate skat

# बैकएंड + वे�?सर्व�?निर्भरताओं के सा�?Skat
pip install -e ".[server]"

# फ्रंटएंड (Node.js 18+ आवश्यक)
cd web && npm install && cd ..
```

**2. वातावर�?कॉन्फ़िग�?करें**

```bash
python scripts/start_tour.py
```

`data/user/settings/*.json` संपादि�?करें और कम से कम आवश्यक फ़ील्�?भरें:

```jsonc
// Runtime configuration now lives in data/user/settings/.
// Model/provider credentials: model_catalog.json
// Ports/CORS/attachments: system.json
// Auth settings: auth.json (JWT secret stays in multi-user/_system/auth/auth_secret)
// PocketBase and sidecars: integrations.json
```

<details>
<summary><b>समर्थि�?LLM प्रदात�?/b></summary>

| प्रदात�?| Binding | डिफ़ॉल्ट Base URL |
|:--|:--|:--|
| AiHubMix | `aihubmix` | `https://aihubmix.com/v1` |
| Anthropic | `anthropic` | `https://api.anthropic.com/v1` |
| Azure OpenAI | `azure_openai` | �?|
| BytePlus | `byteplus` | `https://ark.ap-southeast.bytepluses.com/api/v3` |
| BytePlus Coding Plan | `byteplus_coding_plan` | `https://ark.ap-southeast.bytepluses.com/api/coding/v3` |
| Custom | `custom` | �?|
| Custom (Anthropic API) | `custom_anthropic` | �?|
| DashScope | `dashscope` | `https://dashscope.aliyuncs.com/compatible-mode/v1` |
| DeepSeek | `deepseek` | `https://api.deepseek.com` |
| Gemini | `gemini` | `https://generativelanguage.googleapis.com/v1beta/openai/` |
| GitHub Copilot | `github_copilot` | `https://api.githubcopilot.com` |
| Groq | `groq` | `https://api.groq.com/openai/v1` |
| llama.cpp | `llama_cpp` | `http://localhost:8080/v1` |
| LM Studio | `lm_studio` | `http://localhost:1234/v1` |
| MiniMax | `minimax` | `https://api.minimaxi.com/v1` |
| MiniMax (Anthropic) | `minimax_anthropic` | `https://api.minimaxi.com/anthropic` |
| Mistral | `mistral` | `https://api.mistral.ai/v1` |
| Moonshot | `moonshot` | `https://api.moonshot.cn/v1` |
| Ollama | `ollama` | `http://localhost:11434/v1` |
| OpenAI | `openai` | `https://api.openai.com/v1` |
| OpenAI Codex | `openai_codex` | `https://chatgpt.com/backend-api` |
| OpenRouter | `openrouter` | `https://openrouter.ai/api/v1` |
| OpenVINO Model Server | `ovms` | `http://localhost:8000/v3` |
| Qianfan | `qianfan` | `https://qianfan.baidubce.com/v2` |
| SiliconFlow | `siliconflow` | `https://api.siliconflow.cn/v1` |
| Step Fun | `stepfun` | `https://api.stepfun.com/v1` |
| vLLM/Local | `vllm` | �?|
| VolcEngine | `volcengine` | `https://ark.cn-beijing.volces.com/api/v3` |
| VolcEngine Coding Plan | `volcengine_coding_plan` | `https://ark.cn-beijing.volces.com/api/coding/v3` |
| Xiaomi MIMO | `xiaomi_mimo` | `https://api.xiaomimimo.com/v1` |
| Zhipu AI | `zhipu` | `https://open.bigmodel.cn/api/paas/v4` |

</details>

<details>
<summary><b>समर्थि�?एम्बेडिं�?प्रदात�?/b></summary>

| प्रदात�?| Binding | मॉडल उदाहरण | डिफ़ॉल्ट आयाम |
|:--|:--|:--|:--|
| OpenAI | `openai` | `text-embedding-3-large` | 3072 |
| Azure OpenAI | `azure_openai` | परिनियोज�?ना�?| �?|
| Cohere | `cohere` | `embed-v4.0` | 1024 |
| Jina | `jina` | `jina-embeddings-v3` | 1024 |
| Ollama | `ollama` | `nomic-embed-text` | 768 |
| vLLM / LM Studio | `vllm` | को�?भी एम्बेडिं�?मॉडल | �?|
| OpenAI-संगत | `custom` | �?| �?|

OpenAI-संगत प्रदात�?(DashScope, SiliconFlow, आद�? `custom` या `openai` binding से का�?करते हैं।

</details>

<details>
<summary><b>समर्थि�?वे�?खो�?प्रदात�?/b></summary>

| प्रदात�?| एन्व कुंजी | नो�?|
|:--|:--|:--|
| Brave | `BRAVE_API_KEY` | अनुशंसित, मुफ़्त स्तर |
| Tavily | `TAVILY_API_KEY` | |
| Serper | `SERPER_API_KEY` | Serper के माध्यम से Google परिणाम |
| Jina | `JINA_API_KEY` | |
| SearXNG | �?| सेल्�?होस्�? API कुंजी नही�?|
| DuckDuckGo | �?| API कुंजी नही�?|
| Perplexity | `PERPLEXITY_API_KEY` | API कुंजी आवश्यक |

</details>

**3. सेवाएँ शुरू करें**

सबसे तेज़ तरीका:

```bash
python scripts/start_web.py
```

बैकएंड �?फ्रंटएंड एक सा�?चालू करता है और ब्राउज़र खोलत�?है�?
अल�?अल�?टर्मिन�?मे�?मैन्युअल:

```bash
# Backend (FastAPI)
python -m skat.api.run_server

# Frontend (Next.js) �?दूसर�?टर्मिन�?cd web && npm run dev -- -p 3782
```

| सेवा | डिफ़ॉल्ट पोर्�?|
|:---:|:---:|
| Backend | `8001` |
| Frontend | `3782` |

[http://localhost:3782](http://localhost:3782) खोलें।

### विकल्प C �?Docker

Docker बैकएंड �?फ्रंटएंड को एक कंटेनर मे�?लपेटता है; स्थानी�?Python या Node.js अनावश्यक�?[Docker Desktop](https://www.docker.com/products/docker-desktop/) (या Linux पर Docker Engine + Compose) पर्याप्त है�?
**1. पर्यावरण चर** (नीचे दोनो�?विकल्पों के लि�?आवश्यक)

```bash
git clone https://github.com/ldcr6/Skat.git
cd Skat
python scripts/start_tour.py
```

`data/user/settings/*.json` मे�?कम से कम आवश्यक फ़ील्�?भरें ([विकल्प B](#option-b-manual) जैसा)�?
**2a. आधिकारिक इमेज खींचें (अनुशंसित)**

आधिकारिक इमेज [GitHub Container Registry](https://github.com/ldcr6/Skat/pkgs/container/skat) पर प्रत्येक रिलीज़ के लि�?`linux/amd64` �?`linux/arm64` के लि�?प्रकाशित होती हैं।

```bash
python scripts/docker_compose.py -f docker-compose.ghcr.yml up -d
```

संस्कर�?पि�?करने के लि�?`docker-compose.ghcr.yml` मे�?इमेज टै�?संपादि�?करें:

```yaml
image: ghcr.io/ldcr6/skat:1.0.0  # या :latest
```

**2b. स्रो�?से बिल्�?*

```bash
python scripts/docker_compose.py up -d
```

`Dockerfile` से स्थानी�?रू�?से इमेज बनात�?है और कंटेनर चालू करता है�?
**3. सत्याप�?�?प्रबंध�?*

कंटेनर healthy होने पर [http://localhost:3782](http://localhost:3782) खोलें।

```bash
python scripts/docker_compose.py logs -f   # लॉ�?टे�?python scripts/docker_compose.py down       # कंटेनर रोके�?�?हटाए�?```

<details>
<summary><b>क्लाउड / रिमो�?सर्व�?/b></summary>

रिमो�?सर्व�?पर ब्राउज़र को बैकएंड API का सार्वजनि�?URL चाहिए। `data/user/settings/*.json` मे�?जोड़ें:

```json
{
  "next_public_api_base_external": "https://your-server.com:8001"
}
```

फ्रंटएंड स्टार्टअ�?स्क्रिप्�?रनटाइम पर यह मा�?लागू करती है �?रीबिल्�?अनावश्यक�?
</details>

<details>
<summary><b>प्रमाणीकर�?(सार्वजनि�?डिप्लॉयमें�?</b></summary>

प्रमाणीकर�?**डिफ़ॉल्ट रू�?से अक्ष�?* है �?localhost पर लॉगि�?आवश्यक नहीं। मल्टी-टेनेंट डिप्लॉयमें�?के लि�?नीचे [मल्टी-यूज़र](#multi-user) अनुभाग देखें।

**हेडलेस सिंग�?यूज़�?(बिना `/register` फ्लो):** env वेरिएब�?के माध्यम से पहले एडमि�?को प्री-सी�?करें:

```bash
python -c "from skat.services.auth import hash_password; print(hash_password('yourpassword'))"
```

```jsonc
// Runtime configuration now lives in data/user/settings/.
// Model/provider credentials: model_catalog.json
// Ports/CORS/attachments: system.json
// Auth settings: auth.json (JWT secret stays in multi-user/_system/auth/auth_secret)
// PocketBase and sidecars: integrations.json
```

</details>

<details>
<summary><b>PocketBase साइडका�?(वैकल्पिक ऑथ + स्टोरे�?</b></summary>

PocketBase एक वैकल्पिक हल्क�?बैकएंड है जो बिल्�?इन SQLite/JSON ऑथ और सेशन स्टोरे�?को रिप्ले�?करता है�?
> ⚠️ **PocketBase मो�?अभी केवल सिंग�?यूज़�?के लि�?है�?* डिफ़ॉल्ट स्कीमा मे�?`users` पर `role` फ़ील्�?नही�?है और queries `user_id` से फ़िल्ट�?नही�?होती हैं। मल्टी-यूज़�? `integrations.pocketbase_url` खाली रखें�?
```bash
python scripts/docker_compose.py up -d
open http://localhost:8090/_/
pip install pocketbase
python scripts/pb_setup.py
```

```jsonc
// Runtime configuration now lives in data/user/settings/.
// Model/provider credentials: model_catalog.json
// Ports/CORS/attachments: system.json
// Auth settings: auth.json (JWT secret stays in multi-user/_system/auth/auth_secret)
// PocketBase and sidecars: integrations.json
```

</details>

<details>
<summary><b>डे�?मो�?(हॉ�?रिलो�?</b></summary>

स्रो�?माउं�?करने �?दोनो�?सेवाओं पर हॉ�?रिलो�?के लि�?डे�?ओवरल�?लगाए�?

```bash
python scripts/docker_compose.py -f docker-compose.yml -f docker-compose.dev.yml up
```

`skat/`, `skat_cli/`, `scripts/` �?`web/` मे�?परिवर्तन तुरं�?दिखत�?हैं।

</details>

<details>
<summary><b>कस्ट�?पोर्�?/b></summary>

`data/user/settings/*.json` मे�?डिफ़ॉल्ट पोर्�?ओवरराइ�?करें:

```json
{
  "backend_port": 9001,
  "frontend_port": 4000
}
```

फि�?पुनः आरंभ करें:

```bash
python scripts/docker_compose.py up -d     # या python scripts/docker_compose.py -f docker-compose.ghcr.yml up -d
```

</details>

<details>
<summary><b>डेटा स्थिरत�?/b></summary>

उपयोगकर्ता डेटा �?नॉले�?बे�?Docker वॉल्यू�?के माध्यम से स्थानी�?निर्देशिकाओं पर मै�?होते है�?

| कंटेनर पथ | होस्�?पथ | सामग्री |
|:---|:---|:---|
| `/app/data/user` | `./data/user` | सेटिंग्स, वर्कस्पे�? सत्र, लॉ�?|
| `/app/data/memory` | `./data/memory` | साझा दीर्घकालिक मेमोरी (`SUMMARY.md`, `PROFILE.md`) |
| `/app/data/knowledge_bases` | `./data/knowledge_bases` | अपलो�?दस्तावेज�?�?वेक्टर इंडेक्�?|

`python scripts/docker_compose.py down` के बा�?भी ये निर्देशिकाएँ बनी रहती है�?और अगले `up` पर पुनः उपयो�?होती हैं।

</details>

<details>
<summary><b>Runtime settings / deployment overrides</b></summary>

Runtime settings live in `data/user/settings/*.json`; `model_catalog.json` is the source of truth for model, embedding, and search provider credentials. Non-model runtime settings live in `system.json`, `auth.json`, and `integrations.json`.

Docker startup is JSON-driven via `scripts/docker_compose.py`; use `data/user/settings/*.json` rather than the project-root `.env` or legacy `BACKEND_PORT` / `FRONTEND_PORT` variables.

</details>

### विकल्प D �?केवल CLI

यद�?केवल CLI चाहि�? वे�?फ्रंटएंड के बिना:

```bash
pip install -e ".[cli]"
```

LLM प्रदात�?कॉन्फ़िग�?करना अभी भी आवश्यक है�?सबसे तेज़:

```bash
python scripts/start_tour.py   # फि�?data/user/settings/*.json मे�?API कुंजियाँ भरें
```

कॉन्फ़िगरेशन के बा�?

```bash
skat chat
skat run chat "Explain Fourier transform"
skat run deep_solve "Solve x^2 = 4"
skat kb create my-kb --doc textbook.pdf
```

> पूर्�?गाइड: [Skat CLI](#skat-cli-guide)�?
---

<a id="explore-skat"></a>
## 📖 Skat का अन्वेष�?
<div align="center">
<img src="../../assets/figs/skat-architecture.png" alt="Skat आर्किटेक्च�? width="800">
</div>

### 💬 चै�?�?एकीकृ�?बुद्धिमा�?वर्कस्पे�?
<div align="center">
<img src="../../assets/figs/dt-chat.png" alt="चै�? width="800">
</div>

छह मो�? **एकीकृ�?संदर्भ प्रबंध�?*�?
| मो�?| कार्�?|
|:---|:---|
| **Chat** | RAG, वे�? को�? तर्क, ब्रेनस्टॉर्म, पेपर�?|
| **Deep Solve** | मल्टी-एजें�? उद्धरण�?|
| **क्विज़ जनरेशन** | KB आधारित मूल्यांकन। |
| **Deep Research** | उप-विषय, समानांतर एजें�? उद्धृत रिपोर्ट। |
| **Math Animator** | Manim�?|
| **Visualize** | प्राकृति�?भाषा से SVG, Chart.js, Mermaid या स्वतंत्र HTML�?|

टू�?**वर्कफ़्ल�?से अल�?* �?आप चुनत�?है�?क्या सक्रिय करना है�?
### ✍️ Co-Writer �?मल्टी-दस्तावेज�?AI लेखन वर्कस्पे�?
<div align="center">
<img src="../../assets/figs/dt-cowriter.png" alt="Co-Writer" width="800">
</div>

कई दस्तावेज�?बनाए�? प्रत्येक सहेज�?गय�?�?एक बा�?का मसौद�?नही�? पूर्�?Markdown, AI सह-लेखक�?**फि�?से लिखे�?*, **विस्ता�?*, **संक्षे�?*; अनडू/रीडू; नोटबुक�?
### 📖 Book Engine �?इंटरैक्टिव «जीवं�?पुस्तकें»

<div align="center">
<img src="../../assets/figs/dt-book-0.png" alt="लाइब्रेरी" width="270"><img src="../../assets/figs/dt-book-1.png" alt="रीडर" width="270"><img src="../../assets/figs/dt-book-2.png" alt="एनीमेशन" width="270">
</div>

विषय दे�? नॉले�?बे�?दिखाएँ �?संरचित इंटरैक्टिव पुस्तक: पढ़न�? स्�?परीक्षण और संदर्भ मे�?चर्च�?के लि�?जीवि�?दस्तावेज़।

पर्द�?के पीछे मल्टी-एजें�?रूपरेख�? स्रो�? अध्याय वृक्�? पृष्�?योजन�?और ब्लॉ�?संकलन। आप नियंत्रण मे�? प्रस्ताव समीक्षा, अध्याय पुनःक्रम, किसी भी पृष्�?पर चैट।

13 ब्लॉ�?प्रकार �?पा�? कॉलआउट, क्विज़, फ्लैशकार्ड, को�? आकृत�? डी�?डाइव, एनीमेशन, इंटरैक्टिव, टाइमलाइन, कॉन्सेप्�?ग्राफ़, अनुभाग, उपयोगकर्ता नो�?�?प्रत्येक अपने इंटरैक्टिव घट�?के साथ। वास्तविक सम�?प्रगति टाइमलाइन�?
### 📚 ज्ञा�?प्रबंध�?
<div align="center">
<img src="../../assets/figs/dt-knowledge.png" alt="ज्ञा�? width="800">
</div>

दस्तावेज�?संग्रह, नोट्�?और शिक्षण व्यक्तित्व�?
- **नॉले�?बे�?* �?PDF, TXT, MD�? 
- **नोटबुक** �?Chat, Co-Writer, Book या Deep Research से अंतर्दृष्ट�? रंगो�?से�?- **प्रश्न बैंक** �?जनरे�?कि�?गए क्विज़ देखे�? बुकमार्क और चै�?मे�?@-उल्लेख पिछल�?प्रदर्शन के लिए।
- **Skills** �?`SKILL.md` से कस्ट�?शिक्षण व्यक्तित्व: ना�? विवर�? वैकल्पिक ट्रिगर, सक्रिय होने पर चै�?सिस्टम प्रॉम्प्�?मे�?Markdown�?
### 🧠 मेमोरी

<div align="center">
<img src="../../assets/figs/dt-memory.png" alt="मेमोरी" width="800">
</div>

- **सारांश** �?प्रगति�? 
- **प्रोफ़ाइ�?* �?पसंद, स्तर, लक्ष्य�?TutorBot साझा�?
---

<a id="tutorbot"></a>
### 🦞 TutorBot �?स्थायी स्वायत्त AI ट्यूटर

<div align="center">
<img src="../../assets/figs/tutorbot-architecture.png" alt="TutorBot आर्किटेक्च�? width="800">
</div>

[nanobot](https://github.com/ldcr6/nanobot) पर **बह�?इंस्टेंस** स्थायी एजेंट।

<div align="center">
<img src="../../assets/figs/tb.png" alt="TutorBot" width="800">
</div>

- **Soul टेम्पलेट** �?व्यक्तित्व �?शिक्षण दर्शन।  
- **स्वतंत्र वर्कस्पे�?* �?मेमोरी, सत्र, कौशल; साझा ज्ञा�?परत।  
- **प्रोएक्टिव Heartbeat** �?अनुस्मार�?�?कार्य।  
- **पूर्�?टू�?* �?RAG, को�? वे�? पेपर, तर्क, ब्रेनस्टॉर्म�? 
- **कौशल सीखन�?* �?skill फ़ाइलें।  
- **मल्टी-चैनल** �?Telegram, Discord, Slack, Feishu, WeCom, DingTalk, ईमेल आदि।  
- **टी�?�?उप-एजें�?*�?
```bash
skat bot create math-tutor --persona "Socratic math teacher who uses probing questions"
skat bot create writing-coach --persona "Patient, detail-oriented writing mentor"
skat bot list
```

---

<a id="skat-cli-guide"></a>
### ⌨️ Skat CLI �?एजें�?नेटि�?इंटरफ़ेस

<div align="center">
<img src="../../assets/figs/cli-architecture.png" alt="CLI" width="800">
</div>

बिना ब्राउज़र: क्षमता, KB, सत्र, मेमोरी, TutorBot�?Rich + JSON�?[`SKILL.md`](../../SKILL.md)�?
```bash
skat run chat "Explain the Fourier transform" -t rag --kb textbook
skat run deep_solve "Prove that �? is irrational" -t reason
skat run deep_question "Linear algebra" --config num_questions=5
skat run deep_research "Attention mechanisms in transformers"
skat run visualize "Draw the architecture of a transformer"
```

```bash
skat chat --capability deep_solve --kb my-kb
# REPL मे�? /cap, /tool, /kb, /history, /notebook, /config से तुरं�?बदला�?```

```bash
skat kb create my-kb --doc textbook.pdf
skat kb add my-kb --docs-dir ./papers/
skat kb search my-kb "gradient descent"
skat kb set-default my-kb
```

```bash
skat run chat "Summarize chapter 3" -f rich
skat run chat "Summarize chapter 3" -f json
```

```bash
skat session list
skat session open <id>
```

<details>
<summary><b>पूर्�?CLI संदर्भ</b></summary>

**शीर्�?स्तर**

| कमां�?| विवर�?|
|:---|:---|
| `skat run <capability> <message>` | एक बा�?मे�?क्षमता चलाए�?(`chat`, `deep_solve`, `deep_question`, `deep_research`, `math_animator`, `visualize`) |
| `skat chat` | इंटरैक्टिव REPL (`--capability`, `--tool`, `--kb`, `--language` आद�? |
| `skat serve` | Skat API सर्व�?शुरू करें |

**`skat bot`**

| कमां�?| विवर�?|
|:---|:---|
| `skat bot list` | सभी TutorBot इंस्टेंस |
| `skat bot create <id>` | नय�?बॉ�?बनाए�?और चलाए�?(`--name`, `--persona`, `--model`) |
| `skat bot start <id>` | बॉ�?शुरू |
| `skat bot stop <id>` | बॉ�?रोके�?|

**`skat kb`**

| कमां�?| विवर�?|
|:---|:---|
| `skat kb list` | नॉले�?बे�?सूची |
| `skat kb info <name>` | विवर�?|
| `skat kb create <name>` | दस्तावेज़ो�?से बनाए�?(`--doc`, `--docs-dir`) |
| `skat kb add <name>` | दस्तावेज�?जोड़ें |
| `skat kb search <name> <query>` | खो�?|
| `skat kb set-default <name>` | डिफ़ॉल्ट KB |
| `skat kb delete <name>` | हटाए�?(`--force`) |

**`skat memory`**

| कमां�?| विवर�?|
|:---|:---|
| `skat memory show [file]` | देखे�?(`summary`, `profile`, `all`) |
| `skat memory clear [file]` | साफ़ करें (`--force`) |

**`skat session`**

| कमां�?| विवर�?|
|:---|:---|
| `skat session list` | सत्र सूची (`--limit`) |
| `skat session show <id>` | संदे�?|
| `skat session open <id>` | REPL मे�?जारी रखें |
| `skat session rename <id>` | ना�?बदले�?(`--title`) |
| `skat session delete <id>` | हटाए�?|

**`skat notebook`**

| कमां�?| विवर�?|
|:---|:---|
| `skat notebook list` | नोटबुक सूची |
| `skat notebook create <name>` | बनाए�?(`--description`) |
| `skat notebook show <id>` | रिकॉर्�?|
| `skat notebook add-md <id> <path>` | Markdown आयात |
| `skat notebook replace-md <id> <rec> <path>` | रिकॉर्�?बदले�?|
| `skat notebook remove-record <id> <rec>` | रिकॉर्�?हटाए�?|

**`skat book`**

| कमां�?| विवर�?|
|:---|:---|
| `skat book list` | वर्कस्पे�?मे�?सभी पुस्तकें |
| `skat book health <book_id>` | KB ड्रिफ्�?�?पुस्तक स्वास्थ्�?|
| `skat book refresh-fingerprints <book_id>` | KB फिंगरप्रिं�?ताज़�?करें, पुराने पृष्�?साफ़ करें |

**`skat config` / `plugin` / `provider`**

| कमां�?| विवर�?|
|:---|:---|
| `skat config show` | कॉन्फ़िग सारांश |
| `skat plugin list` | पंजीकृ�?टू�?और क्षमताएँ |
| `skat plugin info <name>` | टू�?या क्षमता विवर�?|
| `skat provider login <provider>` | प्रदात�?प्रमाणीकर�?(`openai-codex` OAuth लॉगि�? `github-copilot` मौजूदा Copilot सत्र सत्यापित करता है) |

</details>

---

<a id="multi-user"></a>
### 👥 मल्टी-यूज़�?�?प्रत�?उपयोगकर्ता वर्कस्पे�?के सा�?साझा डिप्लॉयमें�?
<div align="center">
<img src="../../assets/figs/dt-multi-user.png" alt="मल्टी-यूज़�? width="800">
</div>

प्रमाणीकर�?चालू करने पर Skat एक मल्टी-टेनेंट डिप्लॉयमें�?बन जाता है: **प्रत�?उपयोगकर्ता आइसोलेटे�?वर्कस्पे�?* और **एडमि�?क्यूरेटे�?रिसोर्�?*�?पहला रजिस्ट�?करने वाला एडमि�?बनता है�?बा�?के अकाउंट एडमि�?(इनवाइट-ओनली) द्वारा बनाए जाते है�? प्रत्येक को स्कोप्�?चै�?हिस्ट्री/मेमोरी/नोटबुक/नॉले�?बे�?मिलती है�?
**क्वि�?स्टार्�?(5 स्टेप्�?:**

```bash
# 1. प्रोजेक्�?रू�?data/user/settings/*.json मे�?ऑथ सक्ष�?करें
# Set auth.json enabled=true
# JWT secret is stored in multi-user/_system/auth/auth_secret

# 2. Web स्टै�?रीस्टार्�?करें
python scripts/start_web.py

# 3. http://localhost:3782/register खोले�?और पहला अकाउंट बनाए�?#    पहला रजिस्ट्रेश�?ही सार्वजनि�?है; वह यूज़�?एडमि�?बनता है
#    और /register एंडपॉइंट स्वचालित रू�?से बं�?हो जाता है

# 4. एडमि�?के रू�?मे�?/admin/users �?"Add user" पर जाएं

# 5. प्रत्येक यूज़�?के लि�?स्लाइड�?आइकन क्लि�?करें �?LLM प्रोफाइल,
#    नॉले�?बे�? और Skills असाइ�?करें �?से�?करें
```

**एडमि�?को क्या दिखत�?है:**

- `/settings` पर **पूरा सेटिंग्स पे�?* �?LLM/एम्बेडिं�?सर्च, API कीज़, मॉडल कैटलॉग�?- `/admin/users` पर **यूज़�?मैनेजमें�?* �?अकाउंट बनान�? प्रमोट करना, डिमो�?करना, डिली�?करना�?- **ग्रांट एडिट�?* �?नॉ�?एडमि�?यूज़�?के लि�?मॉडल प्रोफाइल, KB, Skills चुने�? ग्रांट मे�?**केवल लॉजिकल IDs**�?- **ऑडिट ट्रे�?* �?हर ग्रांट बदला�?`multi-user/_system/audit/usage.jsonl` में।

**सामान्�?यूज़�?को क्या मिलत�?है:**

- `multi-user/<uid>/` के तह�?**आइसोलेटे�?वर्कस्पे�?* �?अपना `chat_history.db`, मेमोरी, नोटबुक, KB�?- एडमि�?असाइन्�?KB/स्किल्�?का **री�?ओनली एक्सेस**, "एडमि�?द्वारा असाइन्�? बै�?के साथ।
- **रिडैक्टे�?सेटिंग्स पे�?* �?थी�? लैंग्वेज, ग्रांटेड मॉडल्स का सारांश; API कीज़ नॉ�?एडमि�?को नही�?दिखतीं।
- **स्कोप्�?LLM** �?एडमि�?असाइन्�?मॉडल से चै�? ग्रांट �?होने पर अप-फ्रं�?रिजेक्शन�?
**वर्कस्पे�?लेआउ�?**

```
multi-user/
├── _system/
�?  ├── auth/users.json
�?  ├── auth/auth_secret
�?  ├── grants/<uid>.json
�?  └── audit/usage.jsonl
└── <uid>/
    ├── user/
    �?  ├── chat_history.db
    �?  ├── settings/interface.json
    �?  └── workspace/{chat,co-writer,book,...}
    ├── memory/{SUMMARY.md,PROFILE.md}
    └── knowledge_bases/...
```

**Configuration reference:**

Runtime settings live in `data/user/settings/*.json`. For headless single-user bootstrap, set `username` and `password_hash` in `auth.json`; for multi-user registration, leave those blank and use the identity store.

> ⚠️ **PocketBase मो�?(`integrations.pocketbase_url` से�? केवल सिंग�?यूज़�?* �?को�?`role` फ़ील्�?नही�? `user_id` से फ़िल्ट�?नहीं। मल्टी-यूज़�? `integrations.pocketbase_url` खाली रखें�?
> ⚠️ **सिंग�?प्रोसे�?रिकमेंडेड।** पहले एडमि�?प्रमोश�?को `threading.Lock` से सुरक्षित किया गय�?है�?मल्टी-वर्क�? पहले एडमि�?को ऑफलाइन बनाएं।

<a id="roadmap"></a>
## 🗺�?रोडमैप

| स्थिति | माइलस्टो�?|
|:---:|:---|
| 🎯 | **प्रमाणीकर�?�?लॉगि�?* �?सार्वजनि�?डिप्लॉ�?के लि�?वैकल्पिक लॉगि�?पृष्�?�?बह�?उपयोगकर्ता समर्थन |
| 🎯 | **थी�?�?रू�?* �?विवि�?थी�?�?अनुकूलित UI दिखावट |
| 🎯 | **इंटरैक्श�?मे�?सुधा�?* �?आइकन डिज़ाइ�?�?इंटरैक्श�?विवरणो�?का अनुकूल�?|
| 🔜 | **बेहत�?मेमोरी** �?बेहत�?मेमोरी प्रबंध�?का एकीकर�?|
| 🔜 | **LightRAG एकीकर�?* �?[LightRAG](https://github.com/ldcr6/LightRAG) को उन्न�?नॉले�?बे�?इंजन के रू�?मे�?|
| 🔜 | **दस्तावेज�?साइट** �?गाइड, API संदर्भ �?ट्यूटोरियल सहित पूर्�?दस्तावेज़ीकर�?|

> यद�?Skat उपयोगी लग�?तो [स्टा�?दें](https://github.com/ldcr6/Skat/stargazers) �?हमें प्रोत्साहन मिलत�?है!

---

<a id="community"></a>
## 🌐 समुदाय �?पारिस्थितिकी तंत्�?
| परियोजना | भूमिका |
|:---|:---|
| [**nanobot**](https://github.com/ldcr6/nanobot) | TutorBot इंजन |
| [**LlamaIndex**](https://github.com/run-llama/llama_index) | RAG |
| [**ManimCat**](https://github.com/Wing900/ManimCat) | Math Animator |

| [�?LightRAG](https://github.com/ldcr6/LightRAG) | [🤖 AutoAgent](https://github.com/ldcr6/AutoAgent) | [🔬 AI-Researcher](https://github.com/ldcr6/AI-Researcher) | [🧬 nanobot](https://github.com/ldcr6/nanobot) |
|:---:|:---:|:---:|:---:|
| तेज़ RAG | बिना-को�?एजें�?| स्वचालित अनुसंधान | अल्ट्र�?लाइट एजें�?|

## 🤝 योगदान

<div align="center">

हम चाहत�?है�?कि Skat समुदाय के लि�?उपहा�?बने। 🎁

<a href="https://github.com/ldcr6/Skat/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=ldcr6/Skat&max=999" alt="Contributors" />
</a>
</div>

[CONTRIBUTING.md](../../CONTRIBUTING.md) देखें।

## �?स्टा�?इतिहास

<div align="center">
<a href="https://www.star-history.com/#ldcr6/Skat&type=timeline&legend=top-left">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=ldcr6/Skat&type=timeline&theme=dark&legend=top-left" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=ldcr6/Skat&type=timeline&legend=top-left" />
    <img alt="Star History" src="https://api.star-history.com/svg?repos=ldcr6/Skat&type=timeline&legend=top-left" />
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

[�?Star](https://github.com/ldcr6/Skat/stargazers) · [🐛 Issues](https://github.com/ldcr6/Skat/issues) · [💬 Discussions](https://github.com/ldcr6/Skat/discussions)

---

[Apache License 2.0](../../LICENSE)

<p>
  <img src="https://visitor-badge.laobi.icu/badge?page_id=ldcr6.Skat&style=for-the-badge&color=00d4ff" alt="Views">
</p>

</div>
