<div align="center">

<img src="../../assets/logo.png" alt="Skat" width="140" style="border-radius: 15px;">

# Skat: تعليم شخصي أصلي قائم على الوكلاء


<p align="center">
  <a href="../../README.md"><img alt="English" height="40" src="https://img.shields.io/badge/English-CDCFD4"></a>&nbsp;
  <a href="README_CN.md"><img alt="简体中文" height="40" src="https://img.shields.io/badge/简体中文-CDCFD4"></a>&nbsp;
  <a href="README_JA.md"><img alt="日本語" height="40" src="https://img.shields.io/badge/日本語-CDCFD4"></a>&nbsp;
  <a href="README_ES.md"><img alt="Español" height="40" src="https://img.shields.io/badge/Español-CDCFD4"></a>&nbsp;
  <a href="README_FR.md"><img alt="Français" height="40" src="https://img.shields.io/badge/Français-CDCFD4"></a>&nbsp;
  <a href="README_AR.md"><img alt="Arabic" height="40" src="https://img.shields.io/badge/Arabic-BCDCF7"></a>&nbsp;
  <a href="README_RU.md"><img alt="Русский" height="40" src="https://img.shields.io/badge/Русский-CDCFD4"></a>&nbsp;
  <a href="README_HI.md"><img alt="Hindi" height="40" src="https://img.shields.io/badge/Hindi-CDCFD4"></a>&nbsp;
  <a href="README_PT.md"><img alt="Português" height="40" src="https://img.shields.io/badge/Português-CDCFD4"></a>&nbsp;
  <a href="README_TH.md"><img alt="Thai" height="40" src="https://img.shields.io/badge/Thai-CDCFD4"></a>&nbsp;
  <a href="README_PL.md"><img alt="Polski" height="40" src="https://img.shields.io/badge/Polski-CDCFD4"></a>
</p>

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Next.js 16](https://img.shields.io/badge/Next.js-16-000000?style=flat-square&logo=next.js&logoColor=white)](https://nextjs.org/)
[![License](https://img.shields.io/badge/License-Apache_2.0-blue?style=flat-square)](../../LICENSE)
[![GitHub release](https://img.shields.io/github/v/release/ldcr6/Skat?style=flat-square&color=brightgreen)](https://github.com/ldcr6/Skat/releases)

[![Discord](https://img.shields.io/badge/Discord-Community-5865F2?style=flat-square&logo=discord&logoColor=white)](https://discord.gg/eRsjPgMU4t)
[![Feishu](https://img.shields.io/badge/Feishu-Group-00D4AA?style=flat-square&logo=feishu&logoColor=white)](../../Communication.md)
[![WeChat](https://img.shields.io/badge/WeChat-Group-07C160?style=flat-square&logo=wechat&logoColor=white)](https://github.com/ldcr6/Skat/issues/78)

[الميزات](#key-features) · [البدء](#get-started) · [استكشاف](#explore-skat) · [TutorBot](#tutorbot) · [CLI](#skat-cli) · [متعدد المستخدمين](#multi-user) · [المجتمع](#community)

</div>

---

> 🤝 **نرحّب بجميع أنواع المساهمات!** راجع [دليل المساهمة](../../CONTRIBUTING.md) لاستراتيجية الفروع ومعايير البرمجة وكيفية البدء.
>
> 🗺️ **خارطة الطريق** متتبَّعة بشكل مفتوح في [`ldcr6/Skat#498`](https://github.com/ldcr6/Skat/issues/498) — علّق هناك للتصويت على العناصر أو اقتراح عناصر جديدة.

### 📦 الإصدارات





<details>
<summary><b>الإصدارات السابقة (قبل أكثر من أسبوعين)</b></summary>
































</details>

### 📰 الأخبار








<a id="key-features"></a>
## ✨ الميزات الرئيسية

**أسطح العمل**

- Chat — Chat و Solve و Quiz و Research و Visualize تتشارك جلسة واحدة، قاعدة معرفة، وتاريخ اقتباس، حتى تتمكن من التصعيد في منتصف المحادثة دون فقدان السياق.
- Co-Writer — مساحة عمل Markdown بعرض مقسم حيث يمكن إعادة كتابة أي تحديد أو توسيعه أو اختصاره، اختيارياً مع الاستناد إلى KB أو الويب. تُحفظ المسودات مباشرة في notebooks.
- Book Engine — خط أنابيب متعدد الوكلاء يجمع موادك في «كتب حية» تفاعلية بـ 13 نوع كتلة: اختبارات، بطاقات تعليمية، خطوط زمنية، رسوم بيانية للمفاهيم، عارض GeoGebra مدمج، رسوم متحركة، والمزيد. الصفحات مبصمة بـ KB، حتى يمكن اكتشاف الانحراف.

**مكتبتك**

- Knowledge Bases — مجموعات موسومة بإصدارات وجاهزة لـ RAG، من البداية إلى النهاية على LlamaIndex. كل عملية (إعادة) فهرسة متتبَّعة، قابلة للمقارنة والإرجاع.
- Space — مكتبة مراجعة شخصية تجمع تاريخ الدردشة، notebooks، بنك الأسئلة، وskills التي ينشئها المستخدم (`SKILL.md`) والتي تغير شخصية Skat.
- ذاكرة ثلاثية الطبقات — آثار L1 بإلحاق فقط، حقائق L2 منسقة حسب السطح مع اقتباسات، وتوليف L3 عبر الأسطح. منضدة قابلة للفحص ورسم بياني للذاكرة يتيحان لك تدقيق *لماذا* يعرف Skat ما يعرفه.

**القابلية للتوسيع والتحكم**

- أدوات قابلة للتركيب — RAG، البحث على الويب، تنفيذ الكود، التفكير، العصف الذهني، البحث عن المقالات، تحليل GeoGebra، ومساعدو الدردشة (`ask_user`, `web_fetch`, `write_note`, `list_notebook`, `github_query`). تتصل خوادم MCP جنباً إلى جنب مع الأدوات المدمجة.
- TutorBots شخصية — معلمون دائمون ومستقلون، لكل منهم مساحة عمله الخاصة، soul، skills، وقنوات (Telegram، Discord، Slack، Matrix، Zulip، …). مبنية على [nanobot](https://github.com/ldcr6/nanobot).
- Settings موحدة — منضدة مسودة / Apply واحدة للمظهر، النماذج، embeddings، البحث، القدرات، الذاكرة، خوادم MCP، والأدوات، مع تتبع مشترك للتكلفة لكل استدعاء.
- CLI أصلية للوكلاء — كل قدرة، KB، جلسة، و TutorBot على بعد أمر واحد؛ مخرجات غنية للبشر، JSON منظم للوكلاء. سلِّم [`SKILL.md`](../../SKILL.md) لأي LLM يستخدم الأدوات، وسيتمكن من قيادة Skat بنفسه.
- مصادقة اختيارية — معطلة افتراضياً؛ فعّلها للنشر متعدد المستخدمين مع bcrypt + JWT، لوحة إدارة، و sidecar اختياري لـ PocketBase / OAuth.

---

<a id="get-started"></a>
## 🚀 البدء

يحتوي Skat الآن على أربعة مسارات تثبيت متوازية. جميعها تستخدم نفس بنية تكوين وقت التشغيل:

- توجد الإعدادات في `data/user/settings/` تحت مساحة عملك الحالية، أو تحت `SKAT_HOME` / `skat start --home` عندما تختار واحدة صراحةً.
- يخزن `model_catalog.json` ملفات مزودي النماذج، عناوين URL الأساسية، مفاتيح API، النماذج النشطة، إعدادات embedding، وإعدادات البحث.
- يخزن `system.json` منافذ الإطلاق، قاعدة API العامة، CORS، TLS، وخيارات المرفقات.
- يخزن `auth.json` مفتاح التبديل الاختياري للمصادقة وتجزئة بيانات اعتماد الإقلاع.
- يخزن `integrations.json` sidecars اختيارية مثل PocketBase.
- لم يعد `.env` في جذر المشروع يستخدم كملف تكوين للتطبيق.

للحصول على التطبيق المحلي الكامل، الترتيب الموصى به هو **اختر مساحة عمل ← ثبّت ← `skat init` ← `skat start`**.

### الخيار 1 — تثبيت Skat

استخدم هذا عندما تريد تطبيق الويب المحلي الكامل والـ CLI دون استنساخ المستودع.

```bash
mkdir -p my-skat
cd my-skat
pip install -U skat
skat init
skat start
```

> 🧪 **تجرب v1.4.0 beta؟** يطبّع PyPI `1.4.0-beta` إلى `1.4.0b0`، لذا فإن `pip install -U skat` سيبقى على أحدث إصدار مستقر. اشترك في الإصدار التجريبي بأي من:
>
> ```bash
> pip install --pre -U skat      # أحدث إصدار تجريبي
> pip install -U skat==1.4.0b0   # تثبيت دقيق على v1.4.0-beta
> ```

يكتب `skat init` التكوين تحت `data/user/settings/` في الدليل الذي تشغّله منه. يطلب منك:

- منفذ الخلفية، الافتراضي `8001`
- منفذ الواجهة الأمامية، الافتراضي `3782`
- ربط مزود LLM، عنوان URL الأساسي، مفتاح API، واسم النموذج
- مزود embedding اختياري لـ Knowledge Base / RAG

بعد `skat start`، افتح عنوان URL للواجهة الأمامية المطبوع في الطرفية. مع المنافذ الافتراضية، هذا العنوان هو [http://127.0.0.1:3782](http://127.0.0.1:3782).

أبقِ طرفية `skat start` مفتوحة. اضغط `Ctrl+C` في تلك الطرفية لإيقاف كل من الخلفية والواجهة الأمامية.

ملاحظات:

- يبدأ `skat start` خلفية FastAPI وواجهة Next.js المعبأة معاً.
- لا يتطلب تطبيق الويب المعبأ `git clone` أو `npm install`، لكنه لا يزال يحتاج إلى وقت تشغيل Node.js 20+ محلي.

### الخيار 2 — التثبيت من المصدر

استخدم هذا عندما تطوّر Skat أو تريد التشغيل مباشرة من checkout.
استخدم Python 3.11+ و Node.js 22 LTS للحصول على أقرب تطابق مع CI و Docker.

**1. استنساخ المستودع**

```bash
git clone https://github.com/ldcr6/Skat.git
cd Skat
```

**2. إنشاء بيئة Python**

macOS / Linux مع `venv`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Windows PowerShell مع `venv`:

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

**3. تثبيت الحزمة المحلية وتبعيات الواجهة الأمامية**

```bash
python -m pip install -e .
cd web
npm ci --legacy-peer-deps
cd ..
```

**4. التكوين والبدء**

```bash
skat init
skat start
```

إذا أبلغ `skat start` عن واجهة أمامية موجودة لا تستجيب، أزل ملفات القفل القديمة وابدأ مرة أخرى:

```bash
rm -f web/.next/dev/lock web/.next/lock
skat start
```

إضافات مفيدة للمطورين:

```bash
pip install -e ".[dev]"             # أدوات الاختبارات/lint
pip install -e ".[tutorbot]"        # محرك TutorBot + SDKs القنوات
pip install -e ".[matrix]"          # قناة Matrix بدون E2EE/libolm
pip install -e ".[matrix-e2e]"      # Matrix E2EE؛ يتطلب libolm
pip install -e ".[math-animator]"   # إضافة Manim؛ تتطلب LaTeX/ffmpeg/مكتبات النظام
```

### الخيار 3 — Docker

استخدم هذا عندما تريد تطبيق الويب الكامل في حاوية واحدة. تُنشر الصور إلى GitHub Container Registry:

- `ghcr.io/ldcr6/skat:latest` — إصدار مستقر
- `ghcr.io/ldcr6/skat:pre` — إصدار تجريبي عند توفره

```bash
docker pull ghcr.io/ldcr6/skat:latest
docker run --rm --name skat \
  -p 127.0.0.1:3782:3782 \
  -p 127.0.0.1:8001:8001 \
  -v skat-data:/app/data \
  ghcr.io/ldcr6/skat:latest
```

ثم افتح [http://127.0.0.1:3782](http://127.0.0.1:3782). يتم تخزين التكوين، مفاتيح API، السجلات، ملفات مساحة العمل، الذاكرة، وقواعد المعرفة في الحجم `skat-data` تحت `/app/data`.

#### الاتصال بـ Ollama أو خدمات المضيف الأخرى

داخل حاوية Docker، يشير `localhost` إلى الحاوية نفسها، وليس جهازك المضيف. إذا كنت تشغّل Ollama أو LM Studio أو llama.cpp أو vLLM أو خدمة نموذج أخرى على المضيف، استخدم أحد هذه النهج.

الخيار A — بوابة المضيف، موصى به لتشغيلات Docker العادية:

```bash
docker run --rm --name skat \
  -p 127.0.0.1:3782:3782 \
  -p 127.0.0.1:8001:8001 \
  --add-host=host.docker.internal:host-gateway \
  -v skat-data:/app/data \
  ghcr.io/ldcr6/skat:latest
```

ثم في **Skat Settings → Models**، عيّن عنوان URL الأساسي للمزود إلى `host.docker.internal`:

- نقطة نهاية Ollama LLM: `http://host.docker.internal:11434/v1`
- نقطة نهاية embedding Ollama: `http://host.docker.internal:11434/api/embed`
- LM Studio: `http://host.docker.internal:1234/v1`
- llama.cpp: `http://host.docker.internal:8080/v1`

الخيار B — شبكة المضيف، Linux فقط:

```bash
docker run --network=host \
  -v skat-data:/app/data \
  ghcr.io/ldcr6/skat:latest
```

للتشغيل في الخلفية:

```bash
docker run -d --name skat \
  -p 127.0.0.1:3782:3782 \
  -p 127.0.0.1:8001:8001 \
  -v skat-data:/app/data \
  ghcr.io/ldcr6/skat:latest
docker logs -f skat
```

### الخيار 4 — CLI فقط

استخدم هذا عندما لا تحتاج إلى واجهة الويب.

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

يستخدم `skat init --cli` نفس بنية `data/user/settings/` كما في التطبيق الكامل، ولكن يغيّر سلوك المعالج:

- يتخطى مطالبات منافذ الخلفية/الواجهة الأمامية لأن الاستخدام مع CLI فقط لا يبدأ تطبيق الويب.
- لا يزال يكتب ملفات `system.json` و `auth.json` و `integrations.json` و `model_catalog.json` و `main.yaml` و `agents.yaml` الافتراضية.
- لا يزال يطلب مزود LLM والنموذج النشط.
- يسأل عما إذا كان سيُكوّن embeddings، ولكن الإجابة الافتراضية هي `لا`؛ اختر `نعم` إذا كنت تخطط لاستخدام `skat kb ...` أو أدوات RAG.

أوامر CLI شائعة:

```bash
skat chat
skat chat --capability deep_solve --tool rag --kb my-kb
skat run chat "اشرح تحويل فورييه"
skat run deep_solve "حُل x^2 = 4" --tool rag --kb my-kb
skat kb create my-kb --doc textbook.pdf
skat kb list
skat memory show
skat config show
```

### مرجع التكوين

| الملف | الغرض |
|:---|:---|
| `data/user/settings/model_catalog.json` | ملفات مزودي LLM و embedding والبحث؛ مفاتيح API؛ النماذج النشطة |
| `data/user/settings/system.json` | منافذ الخلفية/الواجهة الأمامية، قاعدة API العامة، CORS، التحقق من SSL، دليل المرفقات |
| `data/user/settings/auth.json` | مفتاح تبديل المصادقة الاختياري، اسم المستخدم، تجزئة كلمة المرور، إعدادات الرمز/الكوكي |
| `data/user/settings/integrations.json` | إعدادات تكامل PocketBase و sidecar الاختيارية |
| `data/user/settings/interface.json` | تفضيلات لغة/سمة/الشريط الجانبي لواجهة المستخدم |
| `data/user/settings/main.yaml` | افتراضيات سلوك وقت التشغيل وحقن المسارات |
| `data/user/settings/agents.yaml` | إعدادات درجة الحرارة والرموز لقدرات/أدوات |

<a id="explore-skat"></a>
## 📖 استكشاف Skat

<div align="center">
<img src="../../assets/figs/skat-architecture.png" alt="Skat Architecture" width="800">
</div>

تعيد إعادة هيكلة v1.4.0-beta تنظيم Skat حول **خمسة أسطح أساسية** — Chat و Co-Writer و Book و Knowledge و Space — بالإضافة إلى **Memory ثلاثية الطبقات** التي توجد تحتها جميعاً ومنضدة عمل **Settings** موحدة تعرض كل مفتاح ضبط. تتركب القدرات (Solve / Quiz / Research / Visualize) والأدوات (RAG، الويب، الكود، التفكير، العصف الذهني، البحث عن المقالات، `ask_user`, `web_fetch`, `write_note`, `list_notebook`, `github_query`) بحرية فوقها.

### 💬 Chat — مساحة عمل ذكية موحدة

<div align="center">
<img src="../../assets/figs/dt-chat.png" alt="Chat Workspace" width="800">
</div>

خيط واحد، خمسة أوضاع، أي أداة. منتقي القدرات موجود في المؤلِّف؛ تنتقل معك نفس الجلسة، قاعدة المعرفة، المرفقات، والمراجع عبر الأوضاع — انتقل من سؤال عابر إلى حل متعدد الوكلاء، إلى اختبار، إلى تقرير بحثي كامل، دون فقدان السياق.

| الوضع | ما يفعله | مبني على |
|:---|:---|:---|
| **Chat** | محادثة مرنة مع أي أداة؛ اختر من RAG، البحث على الويب، تنفيذ الكود، التفكير العميق، العصف الذهني، البحث عن المقالات، تحليل GeoGebra. | RAG مدعوم بـ LlamaIndex + سجل الأدوات |
| **Solve** | خطة متعددة الخطوات → تحقيق → حل → تحقق، مع اقتباسات مصادر دقيقة. | محرك وكيل (`deep_solve`) |
| **Quiz** | توليد أسئلة مُتحقق منها تلقائياً مستندة إلى KB الخاصة بك؛ ينشئ مؤلف دردشة متابعة لكل سؤال. | محرك وكيل (`deep_question`) |
| **Research** | يفكك موضوعاً إلى مواضيع فرعية، ويرسل وكلاء متوازية عبر RAG / الويب / arXiv، وينتج تقريراً مع اقتباسات وتنقيحات تكرارية في وضع الإلحاق. | `pipeline.py` معاد بناؤه (~45% أصغر، الاقتباسات + التقارير التكرارية محفوظة) |
| **Visualize** | يولد رسوم SVG، مخططات Chart.js، رسوم بيانية Mermaid، صفحات HTML تفاعلية، **أو** فيديوهات/قصص مصورة Manim — يختار المحلل `render_type` الصحيح. | خط أنابيب Visualize (Animator مدمج) |

**أدوات دردشة جديدة** صدرت مع إعادة الهيكلة: `ask_user` (يطرح سؤالاً توضيحياً منظماً في منتصف الدور)، `web_fetch` (يسحب عنوان URL محدد إلى السياق)، `write_note` / `list_notebook` (يحفظ ويسرد سجلات notebook من سطح الدردشة)، و `github_query` (عمليات بحث في issue / PR / المستودع). تبقى الأدوات **منفصلة عن سير العمل** — كل وضع يسمح لك بتفعيل الأدوات أو تعطيلها لكل دور.

تحمل الجلسة أيضاً **مخزون مصادر تراكمي** عبر الأدوار، بحيث تبقى الاقتباسات من ضربات RAG / الويب السابقة قابلة لإعادة الاستخدام لاحقاً في نفس المحادثة.

### ✍️ Co-Writer — مساحة عمل كتابة AI متعددة الوثائق

<div align="center">
<img src="../../assets/figs/dt-cowriter.png" alt="Co-Writer" width="800">
</div>

Co-Writer هو منضدة عمل Markdown بعرض مقسم (المحرر الخام على اليسار، المعاينة الحية على اليمين) للملاحظات والتقارير والدروس التعليمية ومسودات بمساعدة AI. كل وثيقة تعيش في مساحة عملها الخاصة مع حفظ تلقائي، Markdown قابل للتنزيل، و**حفظ في Notebook** بنقرة واحدة.

حدد أي نص واختر **إعادة كتابة** أو **توسيع** أو **اختصار** — كل إجراء يُنفذ كتعديل وكيل متتبَّع يمكنه اختيارياً السحب من قاعدة معرفة أو الويب.

### 📖 Book Engine — «كتب حية» تفاعلية

<div align="center">
<img src="../../assets/figs/dt-book.png" alt="Book Engine" width="800">
</div>

أعطِ Skat موضوعاً، وجّهه إلى قاعدة معرفتك، وسينتج كتاباً منظماً وتفاعلياً — ليس تصديراً ثابتاً، بل وثيقة حية يمكنك قراءتها، اختبار نفسك بها، ومناقشتها في السياق.

خلف الكواليس، يتعامل خط أنابيب متعدد الوكلاء مع العمل الشاق: اقتراح مخطط، استرداد المصادر ذات الصلة من KB، تركيب شجرة فصول، تخطيط كل صفحة، وتجميع كل كتلة. تبقى أنت في السيطرة — راجع الاقتراح، أعد ترتيب الفصول، وتحدث بجانب أي صفحة.

تتجمع الصفحات من 13 نوع كتلة — نص، استدعاء، اختبار، بطاقات تعليمية، كود، شكل، غوص عميق، رسوم متحركة، عرض تفاعلي (يشمل الآن **عارض GeoGebra**)، خط زمني، رسم بياني للمفاهيم، قسم، وملاحظة المستخدم.

### 📚 Knowledge Bases — مكتبات وثائق جاهزة لـ RAG

<div align="center">
<img src="../../assets/figs/dt-kb.png" alt="Knowledge Bases" width="800">
</div>

مساحة عمل مخصصة لمجموعات الوثائق التي تشغّل RAG. كل قاعدة معرفة لها أربع علامات تبويب:

- **Files** — تصفح المصادر المرفوعة، وعاين PDFs في الموقع، وشاهد الحجم/الحالة لكل ملف.
- **Add documents** — أضف PDFs، ملفات Office (DOCX / XLSX / PPTX)، Markdown، نص عادي، ونطاق واسع من أنواع ملفات الكود/البيانات. تُوجَّه الوثائق تلقائياً إلى المستخرج المناسب.
- **Index versions** — كل عملية (إعادة) فهرسة هي إصدار متتبَّع. ارجع إلى فهرس سابق، قارن نماذج embedding، أو افحص إحصاءات chunking دون فقدان البناء السابق.
- **Settings** — اختر مزود/نموذج embedding، معلمات chunking، و reranker لـ KB.

تُبنى الفهرسة على **LlamaIndex** من البداية إلى النهاية، مع إعادة فهرسة آمنة من الإعادة، اكتشاف عدم تطابق embedding، ومعالجة مرنة للمتجهات المستمرة الفاسدة.

### 🌐 Space — مكتبة التعلم الشخصية الخاصة بك

<div align="center">
<img src="../../assets/figs/dt-space.png" alt="Space" width="800">
</div>

Space هو نظير **القراءة / المراجعة** للأسطح النشطة. حيث تكون Chat / Co-Writer / Book هي حيث *تنتج*، فإن Space هو حيث يعيش كل ما تنتجه، قابلاً للبحث وإعادة التشغيل.

- **Chat History** — كل محادثة عبر كل وضع، مع إعادة تسمية العنوان، الحذف، والاستئناف.
- **Notebooks** — احفظ مخرجات من Chat و Research و Co-Writer في notebooks مصنفة ومرمزة بالألوان.
- **Question Bank** — كل سؤال اختبار مولد تلقائياً، قابل للتعليم بإشارة مرجعية و@-mention في الدردشة.
- **Skills** — ملفات `SKILL.md` ينشئها المستخدم وتحدد شخصيات تعليم (الاسم، الوصف، المحفزات، الجسم). عندما يكون skill نشطاً، يتم حقنه في prompt نظام الدردشة.

### 🧠 Memory — معمارية ثلاثية الطبقات

<div align="center">
<img src="../../assets/figs/dt-memory.png" alt="Memory Workbench" width="800">
</div>

ذاكرة Skat الآن هي **خط أنابيب ثلاثي الطبقات** مع منضدة عمل قابلة للفحص في `/memory`.

| الطبقة | الدور | التخزين |
|:---|:---|:---|
| **L1 · مرآة مساحة العمل** (LIVE) | أثر إلحاق فقط لكل تفاعل، حسب السطح، حسب اليوم. السجل بدون فقدان لما حدث فعلاً. | `trace/<surface>/<YYYY-MM-DD>.jsonl` |
| **L2 · ملخصات حسب السطح** (CURATED) | حقائق خاصة بالسطح يستخرجها المُجمِّع. كل حقيقة تحمل اقتباسات حواشي تعود إلى آثار L1. | `L2/<surface>.md` |
| **L3 · معرفة عبر الأسطح** (SYNTHESIS) | توليف عبر الأسطح: `profile` الخاص بك، الخط الزمني `recent`، `scope` المعرفة، و `preferences`. ادعاءات محدَّدة، كل واحدة مدعومة بدليل L2. | `L3/<recent\|profile\|scope\|preferences>.md` |

سبعة أسطح تغذي خط الأنابيب: **chat, notebook, quiz, kb, book, tutorbot, cowriter**.

<div align="center">
<img src="../../assets/figs/dt-memgraph.png" alt="Memory Graph" width="800">
</div>

يصور **Memory Graph** (`/memory/graph`) جميع الطبقات الثلاث في وقت واحد: توليف L3 في المركز، حقائق L2 في الحلقة الوسطى، آثار L1 على الخارج، مجمَّعة حسب السطح.

### ⚙️ Settings — مركز تحكم موحد

<div align="center">
<img src="../../assets/figs/dt-settings.png" alt="Settings" width="800">
</div>

تم توحيد سطح الإعدادات في v1.4 وتقسيمه حسب الاهتمام، بنموذج مسودة / **Apply** حتى تكون التغييرات ذرية ويمكن التراجع عنها قبل الحفظ:

- **Appearance** — لغة الواجهة والسمة (Cream, Snow, Dark, Glass).
- **Status** — فحص صحة حي عبر LLM، embedding، البحث، وخلفيات التخزين.
- **LLM**، **Embedding**، **Search** — كاتالوج المزودين، عناوين URL الأساسية، مفاتيح API، واختيار النموذج النشط.
- **Capabilities** — قابلة للضبط لكل قدرة لـ Chat و Solve و Quiz و Research و Visualize و Co-Writer. مدعومة بمظروف `emit_capability_result` موحد و `UsageTracker` مشترك يكشف عن التكلفة لكل استدعاء.
- **Memory** — قم بتبديل تشغيلات المُجمِّع، قم بتكوين الإيقاع والميزانية، وانتقل إلى منضدة الذاكرة.
- **MCP servers** — سجل خوادم Model Context Protocol خارجية؛ تظهر أدواتها جنباً إلى جنب مع الأدوات المدمجة.
- **Tools** — افحص كل أداة مدمجة، معاملاتها، الحالة (مفعَّلة / قريباً)، وحالة نسخ i18n.

---

<a id="tutorbot"></a>
### 🦞 TutorBot — معلمو AI دائمون ومستقلون

<div align="center">
<img src="../../assets/figs/tutorbot-architecture.png" alt="TutorBot Architecture" width="800">
</div>

TutorBot ليس chatbot — إنه **وكيل دائم ومتعدد المثيلات** مبني على [nanobot](https://github.com/ldcr6/nanobot). يدير كل TutorBot حلقة الوكيل الخاصة به مع مساحة عمل، ذاكرة، وشخصية مستقلة.

<div align="center">
<img src="../../assets/figs/dt-tutorbot.png" alt="TutorBot Agents" width="800">
</div>

- **قوالب Soul** — حدد شخصية معلمك، نبرته، وفلسفته في التدريس من خلال ملفات Soul قابلة للتحرير.
- **مساحة عمل مستقلة** — لكل بوت دليله الخاص بذاكرة، جلسات، skills، وتكوين منفصل.
- **نبضات استباقية** — لا تستجيب البوتات فقط — بل تبادر. يتيح نظام Heartbeat المدمج فحوصات دراسية متكررة، تذكيرات بالمراجعة، ومهام مجدولة.
- **الوصول الكامل للأدوات** — كل بوت يصل إلى مجموعة أدوات Skat الكاملة: استرداد RAG، تنفيذ الكود، البحث على الويب، البحث عن الأوراق الأكاديمية، التفكير العميق، والعصف الذهني.
- **تعلم Skills** — علّم بوتك قدرات جديدة بإضافة ملفات skills إلى مساحة عمله.
- **حضور متعدد القنوات** — اربط البوتات بـ Telegram و Discord و Slack و Feishu و WeChat Work و DingTalk و Matrix و QQ و WhatsApp و البريد الإلكتروني، والمزيد.
- **الفرق والوكلاء الفرعيون** — أنشئ وكلاء فرعيين في الخلفية أو نسّق فرق متعددة الوكلاء داخل بوت واحد.

```bash
skat bot create math-tutor --persona "معلم رياضيات سقراطي يستخدم أسئلة استقصائية"
skat bot create writing-coach --persona "مرشد كتابة صبور ومتأنٍ في التفاصيل"
skat bot list                  # شاهد جميع معلميك النشطين
```

---

<a id="skat-cli"></a>
### ⌨️ Skat CLI — واجهة أصلية للوكلاء

<div align="center">
<img src="../../assets/figs/cli-architecture.png" alt="Skat CLI Architecture" width="800">
</div>

Skat أصلي تماماً لـ CLI. كل قدرة، قاعدة معرفة، جلسة، ذاكرة، و TutorBot على بعد أمر واحد — دون الحاجة لمتصفح.

**التنفيذ بأمر واحد**:

```bash
skat run chat "اشرح تحويل فورييه" -t rag --kb textbook
skat run deep_solve "أثبت أن √2 غير منطقي" -t reason
skat run deep_question "الجبر الخطي" --config num_questions=5
skat run deep_research "آليات الانتباه في transformers"
skat run visualize "ارسم معمارية transformer"
```

**REPL تفاعلي**:

```bash
skat chat --capability deep_solve --kb my-kb
# داخل REPL: /cap, /tool, /kb, /history, /notebook, /config للتبديل في الحال
```

**دورة حياة قاعدة المعرفة**:

```bash
skat kb create my-kb --doc textbook.pdf
skat kb add my-kb --docs-dir ./papers/
skat kb search my-kb "الانحدار التدرجي"
skat kb set-default my-kb
```

**وضع إخراج مزدوج**:

```bash
skat run chat "لخص الفصل 3" -f rich    # إخراج ملوّن ومنسّق
skat run chat "لخص الفصل 3" -f json    # أحداث JSON مفصولة بأسطر
```

**استمرارية الجلسة**:

```bash
skat session list
skat session open <id>
```

<details>
<summary><b>مرجع كامل لأوامر CLI</b></summary>

**المستوى الأعلى**

| الأمر | الوصف |
|:---|:---|
| `skat run <capability> <message>` | تشغيل أي قدرة في دور واحد (`chat`, `deep_solve`, `deep_question`, `deep_research`, `math_animator`, `visualize`) |
| `skat chat` | REPL تفاعلي مع `--capability`, `--tool`, `--kb`, `--language` اختيارية |
| `skat serve` | بدء خادم Skat API |

**`skat bot`**

| الأمر | الوصف |
|:---|:---|
| `skat bot list` | سرد جميع مثيلات TutorBot |
| `skat bot create <id>` | إنشاء وبدء بوت جديد (`--name`, `--persona`, `--model`) |
| `skat bot start <id>` | بدء بوت |
| `skat bot stop <id>` | إيقاف بوت |

**`skat kb`**

| الأمر | الوصف |
|:---|:---|
| `skat kb list` | سرد جميع قواعد المعرفة |
| `skat kb info <name>` | عرض تفاصيل قاعدة المعرفة |
| `skat kb create <name>` | إنشاء من وثائق (`--doc`, `--docs-dir`) |
| `skat kb add <name>` | إضافة وثائق بشكل تزايدي |
| `skat kb search <name> <query>` | البحث في قاعدة معرفة |
| `skat kb set-default <name>` | تعيين كـ KB افتراضية |
| `skat kb delete <name>` | حذف قاعدة معرفة (`--force`) |

**`skat memory`**

| الأمر | الوصف |
|:---|:---|
| `skat memory show [file]` | عرض الذاكرة (`summary` أو `profile` أو `all`) |
| `skat memory clear [file]` | مسح الذاكرة (`--force`) |

**`skat session`**

| الأمر | الوصف |
|:---|:---|
| `skat session list` | سرد الجلسات (`--limit`) |
| `skat session show <id>` | عرض رسائل الجلسة |
| `skat session open <id>` | استئناف الجلسة في REPL |
| `skat session rename <id>` | إعادة تسمية جلسة (`--title`) |
| `skat session delete <id>` | حذف جلسة |

**`skat notebook`**

| الأمر | الوصف |
|:---|:---|
| `skat notebook list` | سرد notebooks |
| `skat notebook create <name>` | إنشاء notebook (`--description`) |
| `skat notebook show <id>` | عرض سجلات notebook |
| `skat notebook add-md <id> <path>` | استيراد markdown كسجل |
| `skat notebook replace-md <id> <rec> <path>` | استبدال سجل markdown |
| `skat notebook remove-record <id> <rec>` | إزالة سجل |

**`skat book`**

| الأمر | الوصف |
|:---|:---|
| `skat book list` | سرد جميع الكتب في مساحة العمل |
| `skat book health <book_id>` | فحص انحراف KB وصحة الكتاب |
| `skat book refresh-fingerprints <book_id>` | تحديث بصمات KB ومسح الصفحات القديمة |

**`skat config` / `plugin` / `provider`**

| الأمر | الوصف |
|:---|:---|
| `skat config show` | طباعة ملخص التكوين الحالي |
| `skat plugin list` | سرد الأدوات والقدرات المسجلة |
| `skat plugin info <name>` | عرض تفاصيل الأداة أو القدرة |
| `skat provider login <provider>` | مصادقة المزود |

</details>

---

<a id="multi-user"></a>
### 👥 متعدد المستخدمين — نشر مشترك مع مساحات عمل لكل مستخدم

<div align="center">
<img src="../../assets/figs/dt-multi-user.png" alt="Multi-User" width="800">
</div>

فعّل المصادقة وسيتحول Skat إلى نشر متعدد المستأجرين مع **مساحات عمل معزولة لكل مستخدم** و**موارد منسقة من المسؤول**. أول شخص يسجل يصبح المسؤول ويقوم بتكوين النماذج ومفاتيح API وقواعد المعرفة نيابة عن جميع الآخرين.

**بداية سريعة (5 خطوات):**

```bash
# 1. فعّل auth في data/user/settings/auth.json:
#    {"enabled": true, "token_expire_hours": 24, "cookie_secure": false}

# 2. أعد تشغيل حزمة الويب.
skat start

# 3. افتح http://localhost:3782/register وأنشئ الحساب الأول.
#    التسجيل الأول هو الوحيد العام؛ يصبح هذا المستخدم admin
#    ويتم إغلاق نقطة النهاية /register تلقائياً بعد ذلك.

# 4. كـ admin، انتقل إلى /admin/users → "Add user" لإنشاء حسابات الزملاء.

# 5. لكل مستخدم، انقر على أيقونة شريط التمرير → عيّن ملفات LLM،
#    قواعد المعرفة، و skills. احفظ.
```

**ما يراه المسؤول:**

- **صفحة Settings كاملة** في `/settings` — إدارة مزودي LLM / embedding / البحث، مفاتيح API، كاتالوجات النماذج، و "Apply" وقت التشغيل.
- **إدارة المستخدمين** في `/admin/users` — إنشاء، ترقية، خفض، وحذف الحسابات.
- **محرر المنح** — لكل مستخدم غير admin، اختر ملفات النماذج، قواعد المعرفة، و skills التي يمكنهم استخدامها.
- **سجل التدقيق** — كل تغيير في المنح يُلحق بـ `multi-user/_system/audit/usage.jsonl`.

**ما يحصل عليه المستخدمون العاديون:**

- **مساحة عمل معزولة** تحت `multi-user/<uid>/` — تاريخ الدردشة الخاص بهم (`chat_history.db`)، الذاكرة، notebooks، وقواعد المعرفة الشخصية.
- **وصول للقراءة فقط** لقواعد المعرفة و skills التي عيّنها المسؤول.
- **صفحة Settings منقحة** — السمة، اللغة، وملخص النماذج الممنوحة فقط.
- **LLM ذو نطاق** — تمر أدوار الدردشة عبر النموذج المعيّن من المسؤول.

**بنية مساحة العمل:**

```
multi-user/
├── _system/
│   ├── auth/users.json          # بيانات اعتماد مجزأة، أدوار
│   ├── auth/auth_secret         # سر توقيع JWT (مولّد تلقائياً)
│   ├── grants/<uid>.json        # منح موارد لكل مستخدم (يديرها admin)
│   └── audit/usage.jsonl        # سجل التدقيق
└── <uid>/
    ├── user/
    │   ├── chat_history.db
    │   ├── settings/interface.json
    │   └── workspace/{chat,co-writer,book,...}
    ├── memory/{SUMMARY.md,PROFILE.md}
    └── knowledge_bases/...
```

**مرجع التكوين:**

| الإعداد | مطلوب | الوصف |
|:---|:---|:---|
| `data/user/settings/auth.json: enabled` | نعم | عيّن إلى `true` لتفعيل مصادقة متعددة المستخدمين. الافتراضي `false` (وضع المستخدم الواحد). |
| `multi-user/_system/auth/auth_secret` | موصى به | سر توقيع JWT. يُولَّد تلقائياً عند أول إقلاع مصادق إذا كان مفقوداً. |
| `data/user/settings/auth.json: token_expire_hours` | لا | عمر JWT؛ الافتراضي `24`. |
| `data/user/settings/auth.json: username/password_hash` | لا | بيانات اعتماد إقلاع اختيارية لمستخدم واحد بدون رأس. |
| `data/user/settings/system.json` | لا | يستنبط `skat start` أعلام auth الواجهة الأمامية من إعدادات وقت التشغيل. |

> ⚠️ **وضع PocketBase (`integrations.pocketbase_url` معيّن) لمستخدم واحد فقط.** يجب أن تترك عمليات النشر متعددة المستخدمين `integrations.pocketbase_url` فارغة وتستخدم الخلفية الافتراضية JSON/SQLite.

> ⚠️ **توصية عملية واحدة.** ترقية أول مستخدم إلى admin محمية بـ `threading.Lock` داخل العملية. يجب على عمليات النشر متعددة العمال توفير admin الأول دون اتصال أو دعم متجر المستخدمين بنظام خارجي.

<a id="community"></a>
## 🌐 المجتمع والنظام البيئي

يقف Skat على أكتاف مشاريع مفتوحة المصدر متميزة:

| المشروع | الدور في Skat |
|:---|:---|
| [**nanobot**](https://github.com/ldcr6/nanobot) | محرك وكيل خفيف الوزن يشغّل TutorBot |
| [**LlamaIndex**](https://github.com/run-llama/llama_index) | خط أنابيب RAG والعمود الفقري لفهرسة الوثائق |
| [**ManimCat**](https://github.com/Wing900/ManimCat) | توليد رسوم متحركة رياضية بقيادة AI لـ Math Animator |

**من نظام ldcr6 البيئي:**

| [⚡ LightRAG](https://github.com/ldcr6/LightRAG) | [🤖 AutoAgent](https://github.com/ldcr6/AutoAgent) | [🔬 AI-Researcher](https://github.com/ldcr6/AI-Researcher) | [🧬 nanobot](https://github.com/ldcr6/nanobot) |
|:---:|:---:|:---:|:---:|
| RAG بسيط وسريع | إطار وكلاء بدون كود | بحث آلي | وكيل AI خفيف الوزن |


## 🤝 المساهمة

<div align="center">

نأمل أن يصبح Skat هدية للمجتمع. 🎁

<a href="https://github.com/ldcr6/Skat/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=ldcr6/Skat&max=999" alt="Contributors" />
</a>

</div>

راجع [CONTRIBUTING.md](../../CONTRIBUTING.md) للحصول على إرشادات حول إعداد بيئة التطوير الخاصة بك، معايير الكود، وسير عمل pull request.

## ⭐ تاريخ النجوم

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

[⭐ نجّمنا](https://github.com/ldcr6/Skat/stargazers) · [🐛 أبلغ عن خطأ](https://github.com/ldcr6/Skat/issues) · [💬 المناقشات](https://github.com/ldcr6/Skat/discussions)

---

مرخص بموجب [Apache License 2.0](../../LICENSE).

<p>
  <img src="https://visitor-badge.laobi.icu/badge?page_id=ldcr6.Skat&style=for-the-badge&color=00d4ff" alt="Views">
</p>

</div>
