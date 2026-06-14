<div align="center">

<img src="../../assets/logo.png" alt="Skat" width="140" style="border-radius: 15px;">

# Skat: एजेंट-नेटिव व्यक्तिगत शिक्षण


[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Next.js 16](https://img.shields.io/badge/Next.js-16-000000?style=flat-square&logo=next.js&logoColor=white)](https://nextjs.org/)
[![License](https://img.shields.io/badge/License-Apache_2.0-blue?style=flat-square)](../../LICENSE)
[![GitHub release](https://img.shields.io/github/v/release/ldcr6/Skat?style=flat-square&color=brightgreen)](https://github.com/ldcr6/Skat/releases)

[![Discord](https://img.shields.io/badge/Discord-Community-5865F2?style=flat-square&logo=discord&logoColor=white)](https://discord.gg/eRsjPgMU4t)
[![Feishu](https://img.shields.io/badge/Feishu-Group-00D4AA?style=flat-square&logo=feishu&logoColor=white)](../../Communication.md)
[![WeChat](https://img.shields.io/badge/WeChat-Group-07C160?style=flat-square&logo=wechat&logoColor=white)](https://github.com/ldcr6/Skat/issues/78)

[मुख्य विशेषताएँ](#key-features) · [शुरू करें](#get-started) · [अन्वेषण](#explore-skat) · [TutorBot](#tutorbot) · [CLI](#skat-cli-guide) · [रोडमैप](#roadmap) · [समुदाय](#community)

[🇬🇧 English](../../README.md) · [🇨🇳 中文](README_CN.md) · [🇯🇵 日本語](README_JA.md) · [🇪🇸 Español](README_ES.md) · [🇫🇷 Français](README_FR.md) · [🇸🇦 العربية](README_AR.md) · [🇷🇺 Русский](README_RU.md) · [🇮🇳 हिन्दी](README_HI.md) · [🇵🇹 Português](README_PT.md) · [🇹🇭 ภาษาไทย](README_TH.md) · 🇵🇱 [Polski](README_PL.md)

</div>

---

> 🤝 **हर तरह का योगदान स्वागत है!** शाखा रणनीति, कोड मानक और शुरुआत के लिए [Contributing गाइड](../../CONTRIBUTING.md) देखें।

### 📦 रिलीज़












<details>
<summary><b>पुराने रिलीज़ (2 सप्ताह से अधिक पहले)</b></summary>
























</details>

### 📰 समाचार







<a id="key-features"></a>
## ✨ मुख्य विशेषताएँ

- **एकीकृत चैट वर्कस्पेस** — छह मोड, एक थ्रेड: Chat, Deep Solve, क्विज़, Deep Research, Math Animator और Visualize एक संदर्भ साझा करते हैं।
- **AI Co-Writer** — मल्टी-दस्तावेज़ Markdown वर्कस्पेस में AI सह-लेखक: फिर से लिखें, विस्तार, संक्षेप; KB व वेब।
- **Book Engine** — संरचित इंटरैक्टिव «जीवंत पुस्तकें»: मल्टी-एजेंट पाइपलाइन, 13 ब्लॉक प्रकार (क्विज़, फ्लैशकार्ड, टाइमलाइन, कॉन्सेप्ट ग्राफ़ आदि)।
- **नॉलेज हब** — RAG KB, रंगीन नोटबुक, प्रश्न बैंक, कस्टम Skills से शिक्षण शैली।
- **स्थायी मेमोरी** — प्रगति सारांश व शिक्षार्थी प्रोफ़ाइल; TutorBot के साथ साझा।
- **व्यक्तिगत TutorBot** — चैटबॉट नहीं: स्वायत्त ट्यूटर, अपना वर्कस्पेस, मेमोरी, व्यक्तित्व, कौशल। [nanobot](https://github.com/ldcr6/nanobot)।
- **एजेंट-नेटिव CLI** — क्षमता, KB, सत्र, TutorBot एक कमांड में; Rich व JSON। [`SKILL.md`](../../SKILL.md)।

---

<a id="get-started"></a>
## 🚀 शुरू करें

### पूर्वापेक्षाएँ

शुरू करने से पहले सुनिश्चित करें कि ये स्थापित हैं:

| आवश्यकता | संस्करण | जाँच | नोट |
|:---|:---|:---|:---|
| [Git](https://git-scm.com/) | कोई भी | `git --version` | क्लोन के लिए |
| [Python](https://www.python.org/downloads/) | 3.11+ | `python --version` | बैकएंड |
| [Node.js](https://nodejs.org/) | 20.9+ | `node --version` | लोकल वेब इंस्टॉल के लिए फ्रंटएंड रनटाइम |
| [npm](https://www.npmjs.com/) | Node.js के साथ बंडल | `npm --version` | Node.js के साथ इंस्टॉल |

कम से कम एक LLM प्रदाता की **API कुंजी** आवश्यक है (उदा. [OpenAI](https://platform.openai.com/api-keys), [DeepSeek](https://platform.deepseek.com/), [Anthropic](https://console.anthropic.com/))। सेटअप टूर भरने में मार्गदर्शन देता है।

### विकल्प A — सेटअप टूर (अनुशंसित)

**एक इंटरैक्टिव CLI स्क्रिप्ट** ताजे क्लोन से चलते ऐप तक ले जाती है — बिना मैनुअल `pip install`, `npm install` या `data/user/settings/*.json` संपादन। 7-चरणीय गाइडेड प्रवाह में सब कुछ पता लगाया, इंस्टॉल व कॉन्फ़िगर होता है।

```bash
git clone https://github.com/ldcr6/Skat.git
cd Skat

# Python वर्चुअल वातावरण (एक चुनें):
conda create -n skat python=3.11 && conda activate skat   # Anaconda/Miniconda
python -m venv .venv && source .venv/bin/activate                    # macOS/Linux
python -m venv .venv && .venv\Scripts\activate                       # Windows

# टूर चलाएँ
python scripts/start_tour.py
```

विज़ार्ड पूरा होने पर:

```bash
python scripts/start_web.py
```

> **दैनिक लॉन्च** — आमतौर पर टूर एक बार। बाद में `python scripts/start_web.py` से बैकएंड व फ्रंटएंड एक साथ (फ्रंट URL टर्मिनल में)। `start_tour.py` तभी दोबारा जब प्रदाता/पोर्ट बदलें या extra इंस्टॉल हों। वेब **सेटिंग्स** में **Run Tour** से UI हाइलाइट वॉकथ्रू दोहरा सकते हैं।

<a id="option-b-manual"></a>
### विकल्प B — मैन्युअल स्थानीय इंस्टॉल

पूर्ण नियंत्रण चाहिए तो सब कुछ स्वयं स्थापित व कॉन्फ़िगर करें।

**1. निर्भरताएँ स्थापित करें**

```bash
git clone https://github.com/ldcr6/Skat.git
cd Skat

# वर्चुअल वातावरण बनाएँ व सक्रिय करें (विकल्प A जैसा)
conda create -n skat python=3.11 && conda activate skat

# बैकएंड + वेब सर्वर निर्भरताओं के साथ Skat
pip install -e ".[server]"

# फ्रंटएंड (Node.js 18+ आवश्यक)
cd web && npm install && cd ..
```

**2. वातावरण कॉन्फ़िगर करें**

```bash
python scripts/start_tour.py
```

`data/user/settings/*.json` संपादित करें और कम से कम आवश्यक फ़ील्ड भरें:

```jsonc
// Runtime configuration now lives in data/user/settings/.
// Model/provider credentials: model_catalog.json
// Ports/CORS/attachments: system.json
// Auth settings: auth.json (JWT secret stays in multi-user/_system/auth/auth_secret)
// PocketBase and sidecars: integrations.json
```

<details>
<summary><b>समर्थित LLM प्रदाता</b></summary>

| प्रदाता | Binding | डिफ़ॉल्ट Base URL |
|:--|:--|:--|
| AiHubMix | `aihubmix` | `https://aihubmix.com/v1` |
| Anthropic | `anthropic` | `https://api.anthropic.com/v1` |
| Azure OpenAI | `azure_openai` | — |
| BytePlus | `byteplus` | `https://ark.ap-southeast.bytepluses.com/api/v3` |
| BytePlus Coding Plan | `byteplus_coding_plan` | `https://ark.ap-southeast.bytepluses.com/api/coding/v3` |
| Custom | `custom` | — |
| Custom (Anthropic API) | `custom_anthropic` | — |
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
| vLLM/Local | `vllm` | — |
| VolcEngine | `volcengine` | `https://ark.cn-beijing.volces.com/api/v3` |
| VolcEngine Coding Plan | `volcengine_coding_plan` | `https://ark.cn-beijing.volces.com/api/coding/v3` |
| Xiaomi MIMO | `xiaomi_mimo` | `https://api.xiaomimimo.com/v1` |
| Zhipu AI | `zhipu` | `https://open.bigmodel.cn/api/paas/v4` |

</details>

<details>
<summary><b>समर्थित एम्बेडिंग प्रदाता</b></summary>

| प्रदाता | Binding | मॉडल उदाहरण | डिफ़ॉल्ट आयाम |
|:--|:--|:--|:--|
| OpenAI | `openai` | `text-embedding-3-large` | 3072 |
| Azure OpenAI | `azure_openai` | परिनियोजन नाम | — |
| Cohere | `cohere` | `embed-v4.0` | 1024 |
| Jina | `jina` | `jina-embeddings-v3` | 1024 |
| Ollama | `ollama` | `nomic-embed-text` | 768 |
| vLLM / LM Studio | `vllm` | कोई भी एम्बेडिंग मॉडल | — |
| OpenAI-संगत | `custom` | — | — |

OpenAI-संगत प्रदाता (DashScope, SiliconFlow, आदि) `custom` या `openai` binding से काम करते हैं।

</details>

<details>
<summary><b>समर्थित वेब खोज प्रदाता</b></summary>

| प्रदाता | एन्व कुंजी | नोट |
|:--|:--|:--|
| Brave | `BRAVE_API_KEY` | अनुशंसित, मुफ़्त स्तर |
| Tavily | `TAVILY_API_KEY` | |
| Serper | `SERPER_API_KEY` | Serper के माध्यम से Google परिणाम |
| Jina | `JINA_API_KEY` | |
| SearXNG | — | सेल्फ-होस्ट, API कुंजी नहीं |
| DuckDuckGo | — | API कुंजी नहीं |
| Perplexity | `PERPLEXITY_API_KEY` | API कुंजी आवश्यक |

</details>

**3. सेवाएँ शुरू करें**

सबसे तेज़ तरीका:

```bash
python scripts/start_web.py
```

बैकएंड व फ्रंटएंड एक साथ चालू करता है और ब्राउज़र खोलता है।

अलग-अलग टर्मिनल में मैन्युअल:

```bash
# Backend (FastAPI)
python -m skat.api.run_server

# Frontend (Next.js) — दूसरा टर्मिनल
cd web && npm run dev -- -p 3782
```

| सेवा | डिफ़ॉल्ट पोर्ट |
|:---:|:---:|
| Backend | `8001` |
| Frontend | `3782` |

[http://localhost:3782](http://localhost:3782) खोलें।

### विकल्प C — Docker

Docker बैकएंड व फ्रंटएंड को एक कंटेनर में लपेटता है; स्थानीय Python या Node.js अनावश्यक। [Docker Desktop](https://www.docker.com/products/docker-desktop/) (या Linux पर Docker Engine + Compose) पर्याप्त है।

**1. पर्यावरण चर** (नीचे दोनों विकल्पों के लिए आवश्यक)

```bash
git clone https://github.com/ldcr6/Skat.git
cd Skat
python scripts/start_tour.py
```

`data/user/settings/*.json` में कम से कम आवश्यक फ़ील्ड भरें ([विकल्प B](#option-b-manual) जैसा)।

**2a. आधिकारिक इमेज खींचें (अनुशंसित)**

आधिकारिक इमेज [GitHub Container Registry](https://github.com/ldcr6/Skat/pkgs/container/skat) पर प्रत्येक रिलीज़ के लिए `linux/amd64` व `linux/arm64` के लिए प्रकाशित होती हैं।

```bash
python scripts/docker_compose.py -f docker-compose.ghcr.yml up -d
```

संस्करण पिन करने के लिए `docker-compose.ghcr.yml` में इमेज टैग संपादित करें:

```yaml
image: ghcr.io/ldcr6/skat:1.0.0  # या :latest
```

**2b. स्रोत से बिल्ड**

```bash
python scripts/docker_compose.py up -d
```

`Dockerfile` से स्थानीय रूप से इमेज बनाता है और कंटेनर चालू करता है।

**3. सत्यापन व प्रबंधन**

कंटेनर healthy होने पर [http://localhost:3782](http://localhost:3782) खोलें।

```bash
python scripts/docker_compose.py logs -f   # लॉग टेल
python scripts/docker_compose.py down       # कंटेनर रोकें व हटाएँ
```

<details>
<summary><b>क्लाउड / रिमोट सर्वर</b></summary>

रिमोट सर्वर पर ब्राउज़र को बैकएंड API का सार्वजनिक URL चाहिए। `data/user/settings/*.json` में जोड़ें:

```json
{
  "next_public_api_base_external": "https://your-server.com:8001"
}
```

फ्रंटएंड स्टार्टअप स्क्रिप्ट रनटाइम पर यह मान लागू करती है — रीबिल्ड अनावश्यक।

</details>

<details>
<summary><b>प्रमाणीकरण (सार्वजनिक डिप्लॉयमेंट)</b></summary>

प्रमाणीकरण **डिफ़ॉल्ट रूप से अक्षम** है — localhost पर लॉगिन आवश्यक नहीं। मल्टी-टेनेंट डिप्लॉयमेंट के लिए नीचे [मल्टी-यूज़र](#multi-user) अनुभाग देखें।

**हेडलेस सिंगल-यूज़र (बिना `/register` फ्लो):** env वेरिएबल के माध्यम से पहले एडमिन को प्री-सीड करें:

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
<summary><b>PocketBase साइडकार (वैकल्पिक ऑथ + स्टोरेज)</b></summary>

PocketBase एक वैकल्पिक हल्का बैकएंड है जो बिल्ट-इन SQLite/JSON ऑथ और सेशन स्टोरेज को रिप्लेस करता है।

> ⚠️ **PocketBase मोड अभी केवल सिंगल-यूज़र के लिए है।** डिफ़ॉल्ट स्कीमा में `users` पर `role` फ़ील्ड नहीं है और queries `user_id` से फ़िल्टर नहीं होती हैं। मल्टी-यूज़र: `integrations.pocketbase_url` खाली रखें।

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
<summary><b>डेव मोड (हॉट-रिलोड)</b></summary>

स्रोत माउंट करने व दोनों सेवाओं पर हॉट-रिलोड के लिए डेव ओवरले लगाएँ:

```bash
python scripts/docker_compose.py -f docker-compose.yml -f docker-compose.dev.yml up
```

`skat/`, `skat_cli/`, `scripts/` व `web/` में परिवर्तन तुरंत दिखते हैं।

</details>

<details>
<summary><b>कस्टम पोर्ट</b></summary>

`data/user/settings/*.json` में डिफ़ॉल्ट पोर्ट ओवरराइड करें:

```json
{
  "backend_port": 9001,
  "frontend_port": 4000
}
```

फिर पुनः आरंभ करें:

```bash
python scripts/docker_compose.py up -d     # या python scripts/docker_compose.py -f docker-compose.ghcr.yml up -d
```

</details>

<details>
<summary><b>डेटा स्थिरता</b></summary>

उपयोगकर्ता डेटा व नॉलेज बेस Docker वॉल्यूम के माध्यम से स्थानीय निर्देशिकाओं पर मैप होते हैं:

| कंटेनर पथ | होस्ट पथ | सामग्री |
|:---|:---|:---|
| `/app/data/user` | `./data/user` | सेटिंग्स, वर्कस्पेस, सत्र, लॉग |
| `/app/data/memory` | `./data/memory` | साझा दीर्घकालिक मेमोरी (`SUMMARY.md`, `PROFILE.md`) |
| `/app/data/knowledge_bases` | `./data/knowledge_bases` | अपलोड दस्तावेज़ व वेक्टर इंडेक्स |

`python scripts/docker_compose.py down` के बाद भी ये निर्देशिकाएँ बनी रहती हैं और अगले `up` पर पुनः उपयोग होती हैं।

</details>

<details>
<summary><b>Runtime settings / deployment overrides</b></summary>

Runtime settings live in `data/user/settings/*.json`; `model_catalog.json` is the source of truth for model, embedding, and search provider credentials. Non-model runtime settings live in `system.json`, `auth.json`, and `integrations.json`.

Docker startup is JSON-driven via `scripts/docker_compose.py`; use `data/user/settings/*.json` rather than the project-root `.env` or legacy `BACKEND_PORT` / `FRONTEND_PORT` variables.

</details>

### विकल्प D — केवल CLI

यदि केवल CLI चाहिए, वेब फ्रंटएंड के बिना:

```bash
pip install -e ".[cli]"
```

LLM प्रदाता कॉन्फ़िगर करना अभी भी आवश्यक है। सबसे तेज़:

```bash
python scripts/start_tour.py   # फिर data/user/settings/*.json में API कुंजियाँ भरें
```

कॉन्फ़िगरेशन के बाद:

```bash
skat chat
skat run chat "Explain Fourier transform"
skat run deep_solve "Solve x^2 = 4"
skat kb create my-kb --doc textbook.pdf
```

> पूर्ण गाइड: [Skat CLI](#skat-cli-guide)।

---

<a id="explore-skat"></a>
## 📖 Skat का अन्वेषण

<div align="center">
<img src="../../assets/figs/skat-architecture.png" alt="Skat आर्किटेक्चर" width="800">
</div>

### 💬 चैट — एकीकृत बुद्धिमान वर्कस्पेस

<div align="center">
<img src="../../assets/figs/dt-chat.png" alt="चैट" width="800">
</div>

छह मोड, **एकीकृत संदर्भ प्रबंधन**।

| मोड | कार्य |
|:---|:---|
| **Chat** | RAG, वेब, कोड, तर्क, ब्रेनस्टॉर्म, पेपर। |
| **Deep Solve** | मल्टी-एजेंट, उद्धरण। |
| **क्विज़ जनरेशन** | KB आधारित मूल्यांकन। |
| **Deep Research** | उप-विषय, समानांतर एजेंट, उद्धृत रिपोर्ट। |
| **Math Animator** | Manim। |
| **Visualize** | प्राकृतिक भाषा से SVG, Chart.js, Mermaid या स्वतंत्र HTML। |

टूल **वर्कफ़्लो से अलग** — आप चुनते हैं क्या सक्रिय करना है।

### ✍️ Co-Writer — मल्टी-दस्तावेज़ AI लेखन वर्कस्पेस

<div align="center">
<img src="../../assets/figs/dt-cowriter.png" alt="Co-Writer" width="800">
</div>

कई दस्तावेज़ बनाएं, प्रत्येक सहेजा गया — एक बार का मसौदा नहीं: पूर्ण Markdown, AI सह-लेखक। **फिर से लिखें**, **विस्तार**, **संक्षेप**; अनडू/रीडू; नोटबुक।

### 📖 Book Engine — इंटरैक्टिव «जीवंत पुस्तकें»

<div align="center">
<img src="../../assets/figs/dt-book-0.png" alt="लाइब्रेरी" width="270"><img src="../../assets/figs/dt-book-1.png" alt="रीडर" width="270"><img src="../../assets/figs/dt-book-2.png" alt="एनीमेशन" width="270">
</div>

विषय दें, नॉलेज बेस दिखाएँ — संरचित इंटरैक्टिव पुस्तक: पढ़ने, स्व-परीक्षण और संदर्भ में चर्चा के लिए जीवित दस्तावेज़।

पर्दे के पीछे मल्टी-एजेंट रूपरेखा, स्रोत, अध्याय वृक्ष, पृष्ठ योजना और ब्लॉक संकलन। आप नियंत्रण में: प्रस्ताव समीक्षा, अध्याय पुनःक्रम, किसी भी पृष्ठ पर चैट।

13 ब्लॉक प्रकार — पाठ, कॉलआउट, क्विज़, फ्लैशकार्ड, कोड, आकृति, डीप डाइव, एनीमेशन, इंटरैक्टिव, टाइमलाइन, कॉन्सेप्ट ग्राफ़, अनुभाग, उपयोगकर्ता नोट — प्रत्येक अपने इंटरैक्टिव घटक के साथ। वास्तविक समय प्रगति टाइमलाइन।

### 📚 ज्ञान प्रबंधन

<div align="center">
<img src="../../assets/figs/dt-knowledge.png" alt="ज्ञान" width="800">
</div>

दस्तावेज़ संग्रह, नोट्स और शिक्षण व्यक्तित्व।

- **नॉलेज बेस** — PDF, TXT, MD।  
- **नोटबुक** — Chat, Co-Writer, Book या Deep Research से अंतर्दृष्टि, रंगों से।
- **प्रश्न बैंक** — जनरेट किए गए क्विज़ देखें; बुकमार्क और चैट में @-उल्लेख पिछले प्रदर्शन के लिए।
- **Skills** — `SKILL.md` से कस्टम शिक्षण व्यक्तित्व: नाम, विवरण, वैकल्पिक ट्रिगर, सक्रिय होने पर चैट सिस्टम प्रॉम्प्ट में Markdown।

### 🧠 मेमोरी

<div align="center">
<img src="../../assets/figs/dt-memory.png" alt="मेमोरी" width="800">
</div>

- **सारांश** — प्रगति।  
- **प्रोफ़ाइल** — पसंद, स्तर, लक्ष्य। TutorBot साझा।

---

<a id="tutorbot"></a>
### 🦞 TutorBot — स्थायी स्वायत्त AI ट्यूटर

<div align="center">
<img src="../../assets/figs/tutorbot-architecture.png" alt="TutorBot आर्किटेक्चर" width="800">
</div>

[nanobot](https://github.com/ldcr6/nanobot) पर **बहु-इंस्टेंस** स्थायी एजेंट।

<div align="center">
<img src="../../assets/figs/tb.png" alt="TutorBot" width="800">
</div>

- **Soul टेम्पलेट** — व्यक्तित्व व शिक्षण दर्शन।  
- **स्वतंत्र वर्कस्पेस** — मेमोरी, सत्र, कौशल; साझा ज्ञान परत।  
- **प्रोएक्टिव Heartbeat** — अनुस्मारक व कार्य।  
- **पूर्ण टूल** — RAG, कोड, वेब, पेपर, तर्क, ब्रेनस्टॉर्म।  
- **कौशल सीखना** — skill फ़ाइलें।  
- **मल्टी-चैनल** — Telegram, Discord, Slack, Feishu, WeCom, DingTalk, ईमेल आदि।  
- **टीम व उप-एजेंट**।

```bash
skat bot create math-tutor --persona "Socratic math teacher who uses probing questions"
skat bot create writing-coach --persona "Patient, detail-oriented writing mentor"
skat bot list
```

---

<a id="skat-cli-guide"></a>
### ⌨️ Skat CLI — एजेंट-नेटिव इंटरफ़ेस

<div align="center">
<img src="../../assets/figs/cli-architecture.png" alt="CLI" width="800">
</div>

बिना ब्राउज़र: क्षमता, KB, सत्र, मेमोरी, TutorBot। Rich + JSON। [`SKILL.md`](../../SKILL.md)।

```bash
skat run chat "Explain the Fourier transform" -t rag --kb textbook
skat run deep_solve "Prove that √2 is irrational" -t reason
skat run deep_question "Linear algebra" --config num_questions=5
skat run deep_research "Attention mechanisms in transformers"
skat run visualize "Draw the architecture of a transformer"
```

```bash
skat chat --capability deep_solve --kb my-kb
# REPL में: /cap, /tool, /kb, /history, /notebook, /config से तुरंत बदलाव
```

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
<summary><b>पूर्ण CLI संदर्भ</b></summary>

**शीर्ष स्तर**

| कमांड | विवरण |
|:---|:---|
| `skat run <capability> <message>` | एक बार में क्षमता चलाएँ (`chat`, `deep_solve`, `deep_question`, `deep_research`, `math_animator`, `visualize`) |
| `skat chat` | इंटरैक्टिव REPL (`--capability`, `--tool`, `--kb`, `--language` आदि) |
| `skat serve` | Skat API सर्वर शुरू करें |

**`skat bot`**

| कमांड | विवरण |
|:---|:---|
| `skat bot list` | सभी TutorBot इंस्टेंस |
| `skat bot create <id>` | नया बॉट बनाएँ और चलाएँ (`--name`, `--persona`, `--model`) |
| `skat bot start <id>` | बॉट शुरू |
| `skat bot stop <id>` | बॉट रोकें |

**`skat kb`**

| कमांड | विवरण |
|:---|:---|
| `skat kb list` | नॉलेज बेस सूची |
| `skat kb info <name>` | विवरण |
| `skat kb create <name>` | दस्तावेज़ों से बनाएँ (`--doc`, `--docs-dir`) |
| `skat kb add <name>` | दस्तावेज़ जोड़ें |
| `skat kb search <name> <query>` | खोज |
| `skat kb set-default <name>` | डिफ़ॉल्ट KB |
| `skat kb delete <name>` | हटाएँ (`--force`) |

**`skat memory`**

| कमांड | विवरण |
|:---|:---|
| `skat memory show [file]` | देखें (`summary`, `profile`, `all`) |
| `skat memory clear [file]` | साफ़ करें (`--force`) |

**`skat session`**

| कमांड | विवरण |
|:---|:---|
| `skat session list` | सत्र सूची (`--limit`) |
| `skat session show <id>` | संदेश |
| `skat session open <id>` | REPL में जारी रखें |
| `skat session rename <id>` | नाम बदलें (`--title`) |
| `skat session delete <id>` | हटाएँ |

**`skat notebook`**

| कमांड | विवरण |
|:---|:---|
| `skat notebook list` | नोटबुक सूची |
| `skat notebook create <name>` | बनाएँ (`--description`) |
| `skat notebook show <id>` | रिकॉर्ड |
| `skat notebook add-md <id> <path>` | Markdown आयात |
| `skat notebook replace-md <id> <rec> <path>` | रिकॉर्ड बदलें |
| `skat notebook remove-record <id> <rec>` | रिकॉर्ड हटाएँ |

**`skat book`**

| कमांड | विवरण |
|:---|:---|
| `skat book list` | वर्कस्पेस में सभी पुस्तकें |
| `skat book health <book_id>` | KB ड्रिफ्ट व पुस्तक स्वास्थ्य |
| `skat book refresh-fingerprints <book_id>` | KB फिंगरप्रिंट ताज़ा करें, पुराने पृष्ठ साफ़ करें |

**`skat config` / `plugin` / `provider`**

| कमांड | विवरण |
|:---|:---|
| `skat config show` | कॉन्फ़िग सारांश |
| `skat plugin list` | पंजीकृत टूल और क्षमताएँ |
| `skat plugin info <name>` | टूल या क्षमता विवरण |
| `skat provider login <provider>` | प्रदाता प्रमाणीकरण (`openai-codex` OAuth लॉगिन; `github-copilot` मौजूदा Copilot सत्र सत्यापित करता है) |

</details>

---

<a id="multi-user"></a>
### 👥 मल्टी-यूज़र — प्रति-उपयोगकर्ता वर्कस्पेस के साथ साझा डिप्लॉयमेंट

<div align="center">
<img src="../../assets/figs/dt-multi-user.png" alt="मल्टी-यूज़र" width="800">
</div>

प्रमाणीकरण चालू करने पर Skat एक मल्टी-टेनेंट डिप्लॉयमेंट बन जाता है: **प्रति-उपयोगकर्ता आइसोलेटेड वर्कस्पेस** और **एडमिन-क्यूरेटेड रिसोर्स**। पहला रजिस्टर करने वाला एडमिन बनता है। बाद के अकाउंट एडमिन (इनवाइट-ओनली) द्वारा बनाए जाते हैं, प्रत्येक को स्कोप्ड चैट हिस्ट्री/मेमोरी/नोटबुक/नॉलेज बेस मिलती है।

**क्विक स्टार्ट (5 स्टेप्स):**

```bash
# 1. प्रोजेक्ट रूट data/user/settings/*.json में ऑथ सक्षम करें
# Set auth.json enabled=true
# JWT secret is stored in multi-user/_system/auth/auth_secret

# 2. Web स्टैक रीस्टार्ट करें
python scripts/start_web.py

# 3. http://localhost:3782/register खोलें और पहला अकाउंट बनाएं
#    पहला रजिस्ट्रेशन ही सार्वजनिक है; वह यूज़र एडमिन बनता है
#    और /register एंडपॉइंट स्वचालित रूप से बंद हो जाता है

# 4. एडमिन के रूप में /admin/users → "Add user" पर जाएं

# 5. प्रत्येक यूज़र के लिए स्लाइडर आइकन क्लिक करें → LLM प्रोफाइल,
#    नॉलेज बेस, और Skills असाइन करें → सेव करें
```

**एडमिन को क्या दिखता है:**

- `/settings` पर **पूरा सेटिंग्स पेज** — LLM/एम्बेडिंग/सर्च, API कीज़, मॉडल कैटलॉग।
- `/admin/users` पर **यूज़र मैनेजमेंट** — अकाउंट बनाना, प्रमोट करना, डिमोट करना, डिलीट करना।
- **ग्रांट एडिटर** — नॉन-एडमिन यूज़र के लिए मॉडल प्रोफाइल, KB, Skills चुनें; ग्रांट में **केवल लॉजिकल IDs**।
- **ऑडिट ट्रेल** — हर ग्रांट बदलाव `multi-user/_system/audit/usage.jsonl` में।

**सामान्य यूज़र को क्या मिलता है:**

- `multi-user/<uid>/` के तहत **आइसोलेटेड वर्कस्पेस** — अपना `chat_history.db`, मेमोरी, नोटबुक, KB।
- एडमिन-असाइन्ड KB/स्किल्स का **रीड-ओनली एक्सेस**, "एडमिन द्वारा असाइन्ड" बैज के साथ।
- **रिडैक्टेड सेटिंग्स पेज** — थीम, लैंग्वेज, ग्रांटेड मॉडल्स का सारांश; API कीज़ नॉन-एडमिन को नहीं दिखतीं।
- **स्कोप्ड LLM** — एडमिन-असाइन्ड मॉडल से चैट; ग्रांट न होने पर अप-फ्रंट रिजेक्शन।

**वर्कस्पेस लेआउट:**

```
multi-user/
├── _system/
│   ├── auth/users.json
│   ├── auth/auth_secret
│   ├── grants/<uid>.json
│   └── audit/usage.jsonl
└── <uid>/
    ├── user/
    │   ├── chat_history.db
    │   ├── settings/interface.json
    │   └── workspace/{chat,co-writer,book,...}
    ├── memory/{SUMMARY.md,PROFILE.md}
    └── knowledge_bases/...
```

**Configuration reference:**

Runtime settings live in `data/user/settings/*.json`. For headless single-user bootstrap, set `username` and `password_hash` in `auth.json`; for multi-user registration, leave those blank and use the identity store.

> ⚠️ **PocketBase मोड (`integrations.pocketbase_url` सेट) केवल सिंगल-यूज़र** — कोई `role` फ़ील्ड नहीं, `user_id` से फ़िल्टर नहीं। मल्टी-यूज़र: `integrations.pocketbase_url` खाली रखें।

> ⚠️ **सिंगल-प्रोसेस रिकमेंडेड।** पहले एडमिन प्रमोशन को `threading.Lock` से सुरक्षित किया गया है। मल्टी-वर्कर: पहले एडमिन को ऑफलाइन बनाएं।

<a id="roadmap"></a>
## 🗺️ रोडमैप

| स्थिति | माइलस्टोन |
|:---:|:---|
| 🎯 | **प्रमाणीकरण व लॉगिन** — सार्वजनिक डिप्लॉय के लिए वैकल्पिक लॉगिन पृष्ठ व बहु-उपयोगकर्ता समर्थन |
| 🎯 | **थीम व रूप** — विविध थीम व अनुकूलित UI दिखावट |
| 🎯 | **इंटरैक्शन में सुधार** — आइकन डिज़ाइन व इंटरैक्शन विवरणों का अनुकूलन |
| 🔜 | **बेहतर मेमोरी** — बेहतर मेमोरी प्रबंधन का एकीकरण |
| 🔜 | **LightRAG एकीकरण** — [LightRAG](https://github.com/ldcr6/LightRAG) को उन्नत नॉलेज बेस इंजन के रूप में |
| 🔜 | **दस्तावेज़ साइट** — गाइड, API संदर्भ व ट्यूटोरियल सहित पूर्ण दस्तावेज़ीकरण |

> यदि Skat उपयोगी लगे तो [स्टार दें](https://github.com/ldcr6/Skat/stargazers) — हमें प्रोत्साहन मिलता है!

---

<a id="community"></a>
## 🌐 समुदाय व पारिस्थितिकी तंत्र

| परियोजना | भूमिका |
|:---|:---|
| [**nanobot**](https://github.com/ldcr6/nanobot) | TutorBot इंजन |
| [**LlamaIndex**](https://github.com/run-llama/llama_index) | RAG |
| [**ManimCat**](https://github.com/Wing900/ManimCat) | Math Animator |

| [⚡ LightRAG](https://github.com/ldcr6/LightRAG) | [🤖 AutoAgent](https://github.com/ldcr6/AutoAgent) | [🔬 AI-Researcher](https://github.com/ldcr6/AI-Researcher) | [🧬 nanobot](https://github.com/ldcr6/nanobot) |
|:---:|:---:|:---:|:---:|
| तेज़ RAG | बिना-कोड एजेंट | स्वचालित अनुसंधान | अल्ट्रा-लाइट एजेंट |

## 🤝 योगदान

<div align="center">

हम चाहते हैं कि Skat समुदाय के लिए उपहार बने। 🎁

<a href="https://github.com/ldcr6/Skat/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=ldcr6/Skat&max=999" alt="Contributors" />
</a>
</div>

[CONTRIBUTING.md](../../CONTRIBUTING.md) देखें।

## ⭐ स्टार इतिहास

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

[⭐ Star](https://github.com/ldcr6/Skat/stargazers) · [🐛 Issues](https://github.com/ldcr6/Skat/issues) · [💬 Discussions](https://github.com/ldcr6/Skat/discussions)

---

[Apache License 2.0](../../LICENSE)

<p>
  <img src="https://visitor-badge.laobi.icu/badge?page_id=ldcr6.Skat&style=for-the-badge&color=00d4ff" alt="Views">
</p>

</div>
