<div align="center">

<img src="../../assets/banner.png" alt="Skat" height="56">

# Skat: Tutor铆a Personalizada Nativa para Agentes


<p align="center">
  <a href="../../README.md"><img alt="English" height="40" src="https://img.shields.io/badge/English-CDCFD4"></a>&nbsp;
  <a href="README_CN.md"><img alt="绠�浣撲腑鏂? height="40" src="https://img.shields.io/badge/绠�浣撲腑鏂?CDCFD4"></a>&nbsp;
  <a href="README_JA.md"><img alt="鏃ユ湰瑾? height="40" src="https://img.shields.io/badge/鏃ユ湰瑾?CDCFD4"></a>&nbsp;
  <a href="README_ES.md"><img alt="Espa帽ol" height="40" src="https://img.shields.io/badge/Espa帽ol-BCDCF7"></a>&nbsp;
  <a href="README_FR.md"><img alt="Fran莽ais" height="40" src="https://img.shields.io/badge/Fran莽ais-CDCFD4"></a>&nbsp;
  <a href="README_AR.md"><img alt="Arabic" height="40" src="https://img.shields.io/badge/Arabic-CDCFD4"></a>&nbsp;
  <a href="README_RU.md"><img alt="袪褍褋褋泻懈泄" height="40" src="https://img.shields.io/badge/袪褍褋褋泻懈泄-CDCFD4"></a>&nbsp;
  <a href="README_HI.md"><img alt="Hindi" height="40" src="https://img.shields.io/badge/Hindi-CDCFD4"></a>&nbsp;
  <a href="README_PT.md"><img alt="Portugu锚s" height="40" src="https://img.shields.io/badge/Portugu锚s-CDCFD4"></a>&nbsp;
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

[Caracter铆sticas](#key-features) 路 [Primeros pasos](#get-started) 路 [Explorar](#explore-skat) 路 [TutorBot](#tutorbot) 路 [CLI](#skat-cli) 路 [Multiusuario](#multi-user) 路 [Comunidad](#community)

</div>

---

> 馃 **隆Damos la bienvenida a todo tipo de contribuciones!** Consulta nuestra [Gu铆a de contribuci贸n](../../CONTRIBUTING.md) para conocer la estrategia de ramas, los est谩ndares de c贸digo y c贸mo empezar.
>
> 馃椇锔?**La hoja de ruta** est谩 disponible p煤blicamente en [`ldcr6/Skat#498`](https://github.com/ldcr6/Skat/issues/498) 鈥?comenta para votar elementos o proponer nuevos.

### 馃摝 Lanzamientos





<details>
<summary><b>Lanzamientos anteriores (m谩s de 2 semanas)</b></summary>
































</details>

### 馃摪 Noticias








<a id="key-features"></a>
## 鉁?Caracter铆sticas clave

**Superficies de trabajo**

- Chat 鈥?Chat, Solve, Quiz, Research y Visualize comparten una misma sesi贸n, base de conocimiento e historial de citas, por lo que puedes escalar a mitad de conversaci贸n sin perder contexto.
- Co-Writer 鈥?espacio de trabajo Markdown con vista dividida donde cualquier selecci贸n puede reescribirse, expandirse o acortarse, opcionalmente fundamentada en tu KB o la web. Los borradores se guardan directamente en notebooks.
- Book Engine 鈥?un pipeline multiagente compila tus materiales en 芦libros vivos禄 interactivos con 13 tipos de bloques: quizzes, tarjetas flash, l铆neas de tiempo, grafos de conceptos, un visor GeoGebra integrado, animaciones y m谩s. Las p谩ginas llevan huella digital del KB para detectar desviaciones.

**Tu biblioteca**

- Knowledge Bases 鈥?colecciones versionadas listas para RAG, de extremo a extremo sobre LlamaIndex. Cada (re)indexaci贸n es rastreada, comparable y reversible.
- Space 鈥?una biblioteca personal de revisi贸n que agrupa historial de chat, notebooks, banco de preguntas y skills creados por el usuario (`SKILL.md`) que cambian la personalidad de Skat.
- Memoria de tres capas 鈥?trazas L1 de solo adici贸n, hechos L2 curados por superficie con citas y s铆ntesis L3 entre superficies. Un panel de trabajo inspeccionable y un grafo de memoria te permiten auditar *por qu茅* Skat sabe lo que sabe.

**Extensibilidad y control**

- Herramientas componibles 鈥?RAG, b煤squeda web, ejecuci贸n de c贸digo, razonamiento, lluvia de ideas, b煤squeda de art铆culos, an谩lisis de GeoGebra y ayudantes de chat (`ask_user`, `web_fetch`, `write_note`, `list_notebook`, `github_query`). Los servidores MCP se conectan junto a las herramientas integradas.
- TutorBots personales 鈥?tutores persistentes y aut贸nomos, cada uno con su propio espacio de trabajo, soul, skills y canales (Telegram, Discord, Slack, Matrix, Zulip, 鈥?. Construidos sobre [nanobot](https://github.com/ldcr6/nanobot).
- Settings unificados 鈥?un panel de borrador / Apply para apariencia, modelos, embeddings, b煤squeda, capacidades, memoria, servidores MCP y herramientas, con seguimiento compartido del costo por llamada.
- CLI nativa para agentes 鈥?cada capacidad, KB, sesi贸n y TutorBot est谩 a un comando de distancia; salida enriquecida para humanos, JSON estructurado para agentes. Entrega el [`SKILL.md`](../../SKILL.md) a cualquier LLM con acceso a herramientas y podr谩 operar Skat de forma aut贸noma.
- Autenticaci贸n opcional 鈥?desactivada por defecto; act铆vala para despliegues multiusuario con bcrypt + JWT, un panel de administraci贸n y un sidecar opcional de PocketBase / OAuth.

---

<a id="get-started"></a>
## 馃殌 Primeros pasos

Skat ahora tiene cuatro rutas de instalaci贸n paralelas. Todas utilizan el mismo esquema de configuraci贸n en tiempo de ejecuci贸n:

- Los ajustes se guardan en `data/user/settings/` bajo tu espacio de trabajo actual, o bajo `SKAT_HOME` / `skat start --home` cuando eliges uno expl铆citamente.
- `model_catalog.json` almacena perfiles de proveedores de modelos, URLs base, claves API, modelos activos, configuraci贸n de embeddings y configuraci贸n de b煤squeda.
- `system.json` almacena puertos de inicio, base p煤blica de la API, CORS, TLS y opciones de adjuntos.
- `auth.json` almacena el interruptor de autenticaci贸n opcional y el hash de credenciales de arranque.
- `integrations.json` almacena sidecars opcionales como PocketBase.
- El `.env` en la ra铆z del proyecto ya no se usa como archivo de configuraci贸n de la aplicaci贸n.

Para la aplicaci贸n local completa, el orden recomendado es **elegir un espacio de trabajo 鈫?instalar 鈫?`skat init` 鈫?`skat start`**. `skat start` puede completar los archivos predeterminados faltantes como red de seguridad, pero la configuraci贸n normal del primer inicio debe realizarse mediante `skat init` para que los puertos y la configuraci贸n de modelos sean expl铆citos antes de que arranque la aplicaci贸n web.

### Opci贸n 1 鈥?Instalar Skat

脷sala cuando quieras la aplicaci贸n web local completa y la CLI sin clonar el repositorio.

```bash
mkdir -p my-skat
cd my-skat
pip install -U skat
skat init
skat start
```

> 馃И **驴Probando la beta v1.4.0?** PyPI normaliza `1.4.0-beta` a `1.4.0b0`, as铆 que `pip install -U skat` permanecer谩 en la versi贸n estable m谩s reciente. Activa la versi贸n preliminar con:
>
> ```bash
> pip install --pre -U skat      # 煤ltima versi贸n preliminar
> pip install -U skat==1.4.0b0   # fijar exactamente a v1.4.0-beta
> ```

`skat init` escribe la configuraci贸n en `data/user/settings/` en el directorio donde lo ejecutas. Solicita:

- Puerto del backend, por defecto `8001`
- Puerto del frontend, por defecto `3782`
- Proveedor LLM, URL base, clave API y nombre del modelo
- Proveedor de embeddings opcional para Knowledge Base / RAG

Despu茅s de `skat start`, abre la URL del frontend que se imprime en el terminal. Con los puertos predeterminados, esa URL es [http://127.0.0.1:3782](http://127.0.0.1:3782). Si cambiaste `frontend_port` durante `skat init` o editaste `data/user/settings/system.json` posteriormente, usa el puerto configurado.

Mant茅n abierto el terminal de `skat start`. Presiona `Ctrl+C` en ese terminal para detener el backend y el frontend.

Notas:

- `skat start` inicia el backend FastAPI y el frontend Next.js empaquetado juntos.
- La aplicaci贸n web empaquetada no requiere `git clone` ni `npm install`, pero s铆 necesita un tiempo de ejecuci贸n local de Node.js 20+ para ejecutar el servidor standalone de Next.js.
- Si omites deliberadamente `skat init` para una prueba r谩pida, la aplicaci贸n arranca con puertos seguros por defecto y configuraci贸n de modelos vac铆a; configura los modelos despu茅s en **Settings 鈫?Models**.

### Opci贸n 2 鈥?Instalar desde el c贸digo fuente

脷sala cuando est茅s desarrollando Skat o quieras ejecutarlo directamente desde un checkout.
Usa Python 3.11+ y Node.js 22 LTS para la mejor coincidencia con CI y Docker.

**1. Clonar el repositorio**

```bash
git clone https://github.com/ldcr6/Skat.git
cd Skat
```

**2. Crear un entorno Python**

macOS / Linux con `venv`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Windows PowerShell con `venv`:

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

**3. Instalar el paquete local y las dependencias del frontend**

```bash
python -m pip install -e .
cd web
npm ci --legacy-peer-deps
cd ..
```

Si cambias intencionalmente las dependencias del frontend, usa `npm install --legacy-peer-deps` para actualizar `web/package-lock.json` y luego confirma tanto `web/package.json` como `web/package-lock.json`.

**4. Configurar e iniciar**

```bash
skat init
skat start
```

Las instalaciones desde c贸digo fuente usan el directorio local `web/` para el frontend y lo inician en modo de desarrollo Next.js. Mant茅n abierto el terminal de `skat start` mientras usas la aplicaci贸n.

Si `skat start` reporta un frontend existente que no responde, det茅n el PID indicado en el mensaje. Si no hay ning煤n proceso Next.js en ejecuci贸n, elimina los archivos de bloqueo obsoletos y vuelve a iniciar:

```bash
rm -f web/.next/dev/lock web/.next/lock
skat start
```

Extras 煤tiles para desarrolladores:

```bash
pip install -e ".[dev]"             # herramientas de tests/lint
pip install -e ".[tutorbot]"        # motor TutorBot + SDKs de canales
pip install -e ".[matrix]"          # canal Matrix sin E2EE/libolm
pip install -e ".[matrix-e2e]"      # E2EE Matrix; requiere libolm
pip install -e ".[math-animator]"   # complemento Manim; requiere LaTeX/ffmpeg/librer铆as del sistema
```

### Opci贸n 3 鈥?Docker

脷sala cuando quieras la aplicaci贸n web completa en un contenedor. Las im谩genes se publican en GitHub Container Registry:

- `ghcr.io/ldcr6/skat:latest` 鈥?versi贸n estable
- `ghcr.io/ldcr6/skat:pre` 鈥?versi贸n preliminar, cuando est茅 disponible

```bash
docker pull ghcr.io/ldcr6/skat:latest
docker run --rm --name skat \
  -p 127.0.0.1:3782:3782 \
  -p 127.0.0.1:8001:8001 \
  -v skat-data:/app/data \
  ghcr.io/ldcr6/skat:latest
```

Luego abre [http://127.0.0.1:3782](http://127.0.0.1:3782). La configuraci贸n, claves API, logs, archivos del espacio de trabajo, memoria y bases de conocimiento se almacenan en el volumen `skat-data` bajo `/app/data`.

El contenedor crea `/app/data/user/settings/*.json` autom谩ticamente en el primer inicio. Puedes configurar los proveedores de modelos directamente en la p谩gina de Settings web sin preparar archivos JSON locales manualmente.

Para usar puertos de host diferentes, cambia el lado izquierdo de los mapeos `-p`. Por ejemplo, `-p 127.0.0.1:8088:3782` hace que la interfaz web est茅 disponible en `http://127.0.0.1:8088` mientras el contenedor sigue escuchando en `3782`.

#### Conexi贸n a Ollama u otros servicios del host

Dentro de un contenedor Docker, `localhost` hace referencia al propio contenedor, no a tu m谩quina host. Si ejecutas Ollama, LM Studio, llama.cpp, vLLM u otro servicio de modelos en el host, usa uno de estos enfoques.

Opci贸n A 鈥?puerta de enlace del host, recomendada para ejecuciones Docker normales:

```bash
docker run --rm --name skat \
  -p 127.0.0.1:3782:3782 \
  -p 127.0.0.1:8001:8001 \
  --add-host=host.docker.internal:host-gateway \
  -v skat-data:/app/data \
  ghcr.io/ldcr6/skat:latest
```

Luego en **Skat Settings 鈫?Models**, establece la URL base del proveedor en `host.docker.internal`:

- Endpoint LLM de Ollama: `http://host.docker.internal:11434/v1`
- Endpoint de embeddings de Ollama: `http://host.docker.internal:11434/api/embed`
- LM Studio: `http://host.docker.internal:1234/v1`
- llama.cpp: `http://host.docker.internal:8080/v1`

En Docker Desktop para macOS/Windows, `host.docker.internal` suele estar disponible incluso sin `--add-host`. En Linux, el indicador `--add-host=host.docker.internal:host-gateway` es la forma portable de crear ese nombre de host en Docker Engine moderno.

Opci贸n B 鈥?red del host, solo Linux:

```bash
docker run --network=host \
  -v skat-data:/app/data \
  ghcr.io/ldcr6/skat:latest
```

No se necesita mapeo `-p` en el modo de red del host. El contenedor comparte directamente la red del host, as铆 que abre [http://127.0.0.1:3782](http://127.0.0.1:3782) por defecto, o el `frontend_port` configurado en `/app/data/user/settings/system.json`.

Para ejecutar en segundo plano, a帽ade `-d` y sigue los logs por nombre:

```bash
docker run -d --name skat \
  -p 127.0.0.1:3782:3782 \
  -p 127.0.0.1:8001:8001 \
  -v skat-data:/app/data \
  ghcr.io/ldcr6/skat:latest
docker logs -f skat
```

Para detener una ejecuci贸n Docker en primer plano, presiona `Ctrl+C`. Si usaste el contenedor desacoplado con nombre, ejecuta `docker stop skat`. Antes de iniciar otro contenedor con el mismo nombre, elimina el detenido con `docker rm skat`; el volumen `skat-data` conserva tu configuraci贸n y espacio de trabajo.

### Opci贸n 4 鈥?Solo CLI

脷sala cuando no necesites la interfaz web. El paquete solo-CLI se instala desde un checkout de c贸digo fuente local en lugar de PyPI.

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

`skat init --cli` usa el mismo esquema `data/user/settings/` que la aplicaci贸n completa, pero cambia el comportamiento del asistente:

- Omite las solicitudes de puertos de backend/frontend porque el uso solo-CLI no inicia la aplicaci贸n web.
- A煤n escribe los archivos `system.json`, `auth.json`, `integrations.json`, `model_catalog.json`, `main.yaml` y `agents.yaml` predeterminados.
- A煤n solicita el proveedor y modelo LLM activo.
- Pregunta si configurar embeddings, pero la respuesta predeterminada es `No`; elige `S铆` si planeas usar `skat kb ...` o herramientas RAG.

Comandos CLI comunes:

```bash
skat chat
skat chat --capability deep_solve --tool rag --kb my-kb
skat run chat "Explica la transformada de Fourier"
skat run deep_solve "Resuelve x^2 = 4" --tool rag --kb my-kb
skat kb create my-kb --doc textbook.pdf
skat kb list
skat memory show
skat config show
```

La instalaci贸n local de `skat-cli` no incluye activos web ni dependencias del servidor. Conserva el checkout del c贸digo fuente ya que la instalaci贸n editable apunta a 茅l.

### Referencia de configuraci贸n

La p谩gina de Settings web es el editor recomendado, pero los archivos son JSON/YAML simples y pueden gestionarse directamente:

| Archivo | Prop贸sito |
|:---|:---|
| `data/user/settings/model_catalog.json` | Perfiles de proveedores LLM, embeddings y b煤squeda; claves API; modelos activos |
| `data/user/settings/system.json` | Puertos de backend/frontend, base p煤blica de la API, CORS, verificaci贸n SSL, directorio de adjuntos |
| `data/user/settings/auth.json` | Interruptor de autenticaci贸n opcional, nombre de usuario, hash de contrase帽a, configuraci贸n de tokens/cookies |
| `data/user/settings/integrations.json` | Configuraci贸n de integraci贸n de PocketBase y sidecars opcionales |
| `data/user/settings/interface.json` | Preferencias de idioma/tema/barra lateral de la interfaz |
| `data/user/settings/main.yaml` | Valores predeterminados de comportamiento en tiempo de ejecuci贸n e inyecci贸n de rutas |
| `data/user/settings/agents.yaml` | Configuraci贸n de temperatura y tokens de capacidades/herramientas |

La configuraci贸n m铆nima de modelos puede realizarse en el navegador: abre **Settings 鈫?Models**, a帽ade un perfil LLM, establece la URL base / clave API / nombre del modelo y guarda.

<a id="explore-skat"></a>
## 馃摉 Explorar Skat

<div align="center">
<img src="../../assets/figs/skat-architecture.png" alt="Skat Architecture" width="800">
</div>

La refactorizaci贸n de v1.4.0-beta reorganiza Skat alrededor de **cinco superficies principales** 鈥?Chat, Co-Writer, Book, Knowledge, Space 鈥?m谩s una **Memory de tres capas** que subyace a todas ellas y un panel de trabajo unificado de **Settings** que expone cada ajuste. Las capacidades (Solve / Quiz / Research / Visualize) y las herramientas (RAG, web, c贸digo, razonamiento, lluvia de ideas, b煤squeda de art铆culos, `ask_user`, `web_fetch`, `write_note`, `list_notebook`, `github_query`) se componen libremente sobre ellas.

### 馃挰 Chat 鈥?Espacio de trabajo inteligente unificado

<div align="center">
<img src="../../assets/figs/dt-chat.png" alt="Chat Workspace" width="800">
</div>

Un hilo, cinco modos, cualquier herramienta. El selector de capacidades est谩 en el compositor; la misma sesi贸n, base de conocimiento, adjuntos y referencias viajan contigo entre modos 鈥?cambia de una pregunta casual a resoluci贸n multiagente, a un quiz, a un informe de investigaci贸n completo, sin perder contexto.

| Modo | Qu茅 hace | Construido sobre |
|:---|:---|:---|
| **Chat** | Conversaci贸n flexible con cualquier herramienta; elige entre RAG, b煤squeda web, ejecuci贸n de c贸digo, razonamiento profundo, lluvia de ideas, b煤squeda de art铆culos, an谩lisis de GeoGebra. | RAG respaldado por LlamaIndex + registro de herramientas |
| **Solve** | Plan 鈫?investigar 鈫?resolver 鈫?verificar en m煤ltiples pasos, con citas precisas de fuentes. | Motor agente (`deep_solve`) |
| **Quiz** | Generaci贸n de preguntas autovalidadas fundamentadas en tu KB; genera un compositor de chat de seguimiento por pregunta. | Motor agente (`deep_question`) |
| **Research** | Descompone un tema en subtemas, despacha agentes paralelos a trav茅s de RAG / web / arXiv y produce un informe citado con revisiones iterativas en modo de adici贸n. | `pipeline.py` reconstruido (~45% m谩s peque帽o, citas + informes iterativos preservados) |
| **Visualize** | Genera diagramas SVG, gr谩ficos Chart.js, grafos Mermaid, p谩ginas HTML interactivas **o** videos/storyboards Manim 鈥?el analizador elige el `render_type` correcto. | Pipeline Visualize (Animator integrado) |

**Nuevas herramientas de chat** lanzadas con la refactorizaci贸n: `ask_user` (hace una pregunta de aclaraci贸n estructurada a mitad de turno), `web_fetch` (incorpora una URL espec铆fica al contexto), `write_note` / `list_notebook` (guarda y lista registros de notebook desde la superficie de chat) y `github_query` (consultas de issues / PR / repositorios). Las herramientas permanecen **desacopladas de los flujos de trabajo** 鈥?cada modo te permite activar o desactivar herramientas por turno.

Una sesi贸n tambi茅n lleva un **inventario acumulado de fuentes** entre turnos, por lo que las citas de RAG / web anteriores permanecen reutilizables m谩s tarde en la misma conversaci贸n.

### 鉁嶏笍 Co-Writer 鈥?Espacio de trabajo de escritura AI multidocumento

<div align="center">
<img src="../../assets/figs/dt-cowriter.png" alt="Co-Writer" width="800">
</div>

Co-Writer es un banco de trabajo Markdown con vista dividida (editor sin formato a la izquierda, vista previa en vivo a la derecha) para notas, informes, tutoriales y borradores asistidos por IA. Cada documento vive en su propio espacio de trabajo con guardado autom谩tico, Markdown descargable y **Guardar en Notebook** con un clic.

Selecciona cualquier texto y elige **Reescribir**, **Expandir** o **Acortar** 鈥?cada acci贸n se ejecuta como una edici贸n de agente rastreada que opcionalmente puede extraer de una base de conocimiento o la web.

### 馃摉 Book Engine 鈥?芦Libros vivos禄 interactivos

<div align="center">
<img src="../../assets/figs/dt-book.png" alt="Book Engine" width="800">
</div>

Dale a Skat un tema, ap煤ntalo a tu base de conocimiento y produce un libro estructurado e interactivo 鈥?no una exportaci贸n est谩tica, sino un documento vivo que puedes leer, hacerte preguntas sobre 茅l y discutir en contexto.

Detr谩s de escena, un pipeline multiagente maneja el trabajo pesado: proponer un esquema, recuperar fuentes relevantes de tu KB, sintetizar un 谩rbol de cap铆tulos, planificar cada p谩gina y compilar cada bloque. T煤 mantienes el control 鈥?revisa la propuesta, reordena cap铆tulos y chatea junto a cualquier p谩gina.

Las p谩ginas se ensamblan a partir de 13 tipos de bloques 鈥?texto, llamada, quiz, tarjetas flash, c贸digo, figura, inmersi贸n profunda, animaci贸n, demo interactiva (ahora incluyendo un **visor GeoGebra**), l铆nea de tiempo, grafo de conceptos, secci贸n y nota de usuario.

### 馃摎 Knowledge Bases 鈥?Bibliotecas de documentos listas para RAG

<div align="center">
<img src="../../assets/figs/dt-kb.png" alt="Knowledge Bases" width="800">
</div>

Un espacio de trabajo dedicado para las colecciones de documentos que impulsan RAG. Cada base de conocimiento tiene cuatro pesta帽as:

- **Files** 鈥?Explora las fuentes subidas, previsualiza PDFs en l铆nea y consulta el tama帽o/estado por archivo.
- **Add documents** 鈥?A帽ade PDFs, archivos Office (DOCX / XLSX / PPTX), Markdown, texto plano y una amplia variedad de tipos de archivos de c贸digo/datos. Los documentos se enrutan autom谩ticamente al extractor apropiado.
- **Index versions** 鈥?Cada (re)indexaci贸n es una versi贸n rastreada. Vuelve a un 铆ndice anterior, compara modelos de embeddings o inspecciona estad铆sticas de chunking sin perder la compilaci贸n anterior.
- **Settings** 鈥?Elige el proveedor/modelo de embeddings, los par谩metros de chunking y el reranker para la KB.

La indexaci贸n est谩 construida sobre **LlamaIndex** de extremo a extremo, con reindexado seguro ante fallos, detecci贸n de incompatibilidad de embeddings y manejo resiliente de vectores persistidos corruptos.

### 馃寪 Space 鈥?Tu biblioteca personal de aprendizaje

<div align="center">
<img src="../../assets/figs/dt-space.png" alt="Space" width="800">
</div>

Space es la contraparte de **lectura / revisi贸n** de las superficies activas. Donde Chat / Co-Writer / Book son donde *produces*, Space es donde vive todo lo que produces, con b煤squeda y reproducci贸n.

- **Chat History** 鈥?Cada conversaci贸n en todos los modos, con renombrado de t铆tulo, eliminaci贸n y reanudaci贸n.
- **Notebooks** 鈥?Guarda salidas de Chat, Research y Co-Writer en notebooks categorizados y codificados por color.
- **Question Bank** 鈥?Cada pregunta de quiz generada autom谩ticamente, marcable con favorito y mencionable con @ en el chat.
- **Skills** 鈥?Archivos `SKILL.md` creados por el usuario que definen personas de ense帽anza (nombre, descripci贸n, disparadores, cuerpo). Cuando est谩 activo, un skill se inyecta en el prompt del sistema del chat.

### 馃 Memory 鈥?Arquitectura de tres capas

<div align="center">
<img src="../../assets/figs/dt-memory.png" alt="Memory Workbench" width="800">
</div>

La memoria de Skat es ahora un **pipeline de tres capas** con un panel de trabajo inspeccionable en `/memory`. El modelo de dos archivos v1 `SUMMARY.md` / `PROFILE.md` ha desaparecido; todo se migra al nuevo esquema en el primer inicio.

| Capa | Rol | Almacenamiento |
|:---|:---|:---|
| **L1 路 Espejo del espacio de trabajo** (EN VIVO) | Traza de solo adici贸n de cada interacci贸n, por superficie, por d铆a. El registro sin p茅rdidas de lo que realmente sucedi贸. | `trace/<surface>/<YYYY-MM-DD>.jsonl` |
| **L2 路 Res煤menes por superficie** (CURADO) | Hechos espec铆ficos de la superficie extra铆dos por el consolidador. Cada hecho lleva citas de notas a pie de p谩gina de regreso a las trazas L1. | `L2/<surface>.md` |
| **L3 路 Conocimiento entre superficies** (S脥NTESIS) | S铆ntesis entre superficies: tu `profile`, l铆nea de tiempo `recent`, `scope` del conocimiento y `preferences`. Afirmaciones matizadas, cada una respaldada por evidencia L2. | `L3/<recent\|profile\|scope\|preferences>.md` |

Siete superficies alimentan el pipeline: **chat, notebook, quiz, kb, book, tutorbot, cowriter**. El consolidador est谩 impulsado por LLM y se ejecuta de forma as铆ncrona 鈥?puedes dispararlo desde el panel de trabajo y ver la propagaci贸n L1 鈫?L2 鈫?L3.

<div align="center">
<img src="../../assets/figs/dt-memgraph.png" alt="Memory Graph" width="800">
</div>

El **Memory Graph** (`/memory/graph`) renderiza las tres capas a la vez: s铆ntesis L3 en el centro, hechos L2 en el anillo intermedio, trazas L1 en el exterior, agrupadas por superficie. Pasa el cursor sobre cualquier nodo para una vista previa en l铆nea; haz clic para bloquear el resaltado y rastrear las referencias L3 鈫?L2 鈫?L1 hacia adentro.

### 鈿欙笍 Settings 鈥?Centro de control unificado

<div align="center">
<img src="../../assets/figs/dt-settings.png" alt="Settings" width="800">
</div>

La superficie de ajustes se unific贸 en v1.4 y se dividi贸 por 谩mbito, con un modelo de borrador / **Apply** para que los cambios sean at贸micos y puedan revertirse antes de guardar:

- **Appearance** 鈥?Idioma de la interfaz y tema (Cream, Snow, Dark, Glass).
- **Status** 鈥?Sonda de salud en vivo para LLM, embeddings, b煤squeda y backends de almacenamiento.
- **LLM**, **Embedding**, **Search** 鈥?Cat谩logo de proveedores, URLs base, claves API y selecci贸n de modelos activos.
- **Capabilities** 鈥?Ajustables por capacidad para Chat, Solve, Quiz, Research, Visualize y Co-Writer. Respaldados por un envoltorio unificado `emit_capability_result` y un `UsageTracker` compartido que muestra el costo por llamada.
- **Memory** 鈥?Activa/desactiva ejecuciones del consolidador, configura la cadencia y el presupuesto, y accede al panel de trabajo de memoria.
- **MCP servers** 鈥?Registra servidores externos de Model Context Protocol; sus herramientas se muestran junto a las herramientas integradas.
- **Tools** 鈥?Inspecciona cada herramienta integrada, sus par谩metros, estado (habilitado / pr贸ximamente) y estado de i18n.

---

<a id="tutorbot"></a>
### 馃 TutorBot 鈥?Tutores de IA persistentes y aut贸nomos

<div align="center">
<img src="../../assets/figs/tutorbot-architecture.png" alt="TutorBot Architecture" width="800">
</div>

TutorBot no es un chatbot 鈥?es un **agente persistente de m煤ltiples instancias** construido sobre [nanobot](https://github.com/ldcr6/nanobot). Cada TutorBot ejecuta su propio bucle de agente con espacio de trabajo, memoria y personalidad independientes.

<div align="center">
<img src="../../assets/figs/dt-tutorbot.png" alt="TutorBot Agents" width="800">
</div>

- **Plantillas Soul** 鈥?Define la personalidad, el tono y la filosof铆a de ense帽anza de tu tutor mediante archivos Soul editables.
- **Espacio de trabajo independiente** 鈥?Cada bot tiene su propio directorio con memoria, sesiones, skills y configuraci贸n separados.
- **Latido proactivo** 鈥?Los bots no solo responden 鈥?toman la iniciativa. El sistema de Heartbeat integrado permite revisiones de estudio recurrentes, recordatorios de repaso y tareas programadas.
- **Acceso completo a herramientas** 鈥?Cada bot accede al conjunto de herramientas completo de Skat: recuperaci贸n RAG, ejecuci贸n de c贸digo, b煤squeda web, b煤squeda de art铆culos acad茅micos, razonamiento profundo y lluvia de ideas.
- **Aprendizaje de Skills** 鈥?Ense帽a a tu bot nuevas habilidades a帽adiendo archivos de skills a su espacio de trabajo.
- **Presencia multicanal** 鈥?Conecta bots a Telegram, Discord, Slack, Feishu, WeChat Work, DingTalk, Matrix, QQ, WhatsApp, Email y m谩s.
- **Equipos y subagentes** 鈥?Genera subagentes en segundo plano u orquesta equipos de m煤ltiples agentes dentro de un solo bot.

```bash
skat bot create math-tutor --persona "Profesor de matem谩ticas socr谩tico que usa preguntas de sondeo"
skat bot create writing-coach --persona "Mentor de escritura paciente y orientado a los detalles"
skat bot list                  # Ver todos tus tutores activos
```

---

<a id="skat-cli"></a>
### 鈱笍 Skat CLI 鈥?Interfaz nativa para agentes

<div align="center">
<img src="../../assets/figs/cli-architecture.png" alt="Skat CLI Architecture" width="800">
</div>

Skat es completamente nativo para CLI. Cada capacidad, base de conocimiento, sesi贸n, memoria y TutorBot est谩 a un comando de distancia 鈥?sin necesidad de navegador. La CLI sirve tanto a humanos (con renderizado enriquecido en terminal) como a agentes de IA (con salida JSON estructurada).

**Ejecuci贸n en un solo paso** 鈥?Ejecuta cualquier capacidad directamente desde el terminal:

```bash
skat run chat "Explica la transformada de Fourier" -t rag --kb textbook
skat run deep_solve "Demuestra que 鈭? es irracional" -t reason
skat run deep_question "脕lgebra lineal" --config num_questions=5
skat run deep_research "Mecanismos de atenci贸n en transformers"
skat run visualize "Dibuja la arquitectura de un transformer"
```

**REPL interactivo** 鈥?Una sesi贸n de chat persistente con cambio de modo en vivo:

```bash
skat chat --capability deep_solve --kb my-kb
# Dentro del REPL: /cap, /tool, /kb, /history, /notebook, /config para cambiar al instante
```

**Ciclo de vida de la base de conocimiento**:

```bash
skat kb create my-kb --doc textbook.pdf       # Crear desde documento
skat kb add my-kb --docs-dir ./papers/         # A帽adir carpeta de art铆culos
skat kb search my-kb "descenso de gradiente"   # Buscar directamente
skat kb set-default my-kb                      # Establecer como KB predeterminada
```

**Modo de salida dual**:

```bash
skat run chat "Resume el cap铆tulo 3" -f rich    # Salida formateada y coloreada
skat run chat "Resume el cap铆tulo 3" -f json    # Eventos JSON delimitados por l铆neas
```

**Continuidad de sesi贸n**:

```bash
skat session list                              # Listar todas las sesiones
skat session open <id>                         # Reanudar en REPL
```

<details>
<summary><b>Referencia completa de comandos CLI</b></summary>

**Nivel superior**

| Comando | Descripci贸n |
|:---|:---|
| `skat run <capability> <message>` | Ejecutar cualquier capacidad en un solo turno (`chat`, `deep_solve`, `deep_question`, `deep_research`, `math_animator`, `visualize`) |
| `skat chat` | REPL interactivo con `--capability`, `--tool`, `--kb`, `--language` opcionales |
| `skat serve` | Iniciar el servidor de API de Skat |

**`skat bot`**

| Comando | Descripci贸n |
|:---|:---|
| `skat bot list` | Listar todas las instancias de TutorBot |
| `skat bot create <id>` | Crear e iniciar un nuevo bot (`--name`, `--persona`, `--model`) |
| `skat bot start <id>` | Iniciar un bot |
| `skat bot stop <id>` | Detener un bot |

**`skat kb`**

| Comando | Descripci贸n |
|:---|:---|
| `skat kb list` | Listar todas las bases de conocimiento |
| `skat kb info <name>` | Mostrar detalles de la base de conocimiento |
| `skat kb create <name>` | Crear desde documentos (`--doc`, `--docs-dir`) |
| `skat kb add <name>` | A帽adir documentos incrementalmente |
| `skat kb search <name> <query>` | Buscar en una base de conocimiento |
| `skat kb set-default <name>` | Establecer como KB predeterminada |
| `skat kb delete <name>` | Eliminar una base de conocimiento (`--force`) |

**`skat memory`**

| Comando | Descripci贸n |
|:---|:---|
| `skat memory show [file]` | Ver memoria (`summary`, `profile` o `all`) |
| `skat memory clear [file]` | Borrar memoria (`--force`) |

**`skat session`**

| Comando | Descripci贸n |
|:---|:---|
| `skat session list` | Listar sesiones (`--limit`) |
| `skat session show <id>` | Ver mensajes de la sesi贸n |
| `skat session open <id>` | Reanudar sesi贸n en REPL |
| `skat session rename <id>` | Renombrar una sesi贸n (`--title`) |
| `skat session delete <id>` | Eliminar una sesi贸n |

**`skat notebook`**

| Comando | Descripci贸n |
|:---|:---|
| `skat notebook list` | Listar notebooks |
| `skat notebook create <name>` | Crear un notebook (`--description`) |
| `skat notebook show <id>` | Ver registros del notebook |
| `skat notebook add-md <id> <path>` | Importar markdown como registro |
| `skat notebook replace-md <id> <rec> <path>` | Reemplazar un registro markdown |
| `skat notebook remove-record <id> <rec>` | Eliminar un registro |

**`skat book`**

| Comando | Descripci贸n |
|:---|:---|
| `skat book list` | Listar todos los libros en el espacio de trabajo |
| `skat book health <book_id>` | Verificar la deriva del KB y la salud del libro |
| `skat book refresh-fingerprints <book_id>` | Actualizar huellas digitales del KB y borrar p谩ginas obsoletas |

**`skat config` / `plugin` / `provider`**

| Comando | Descripci贸n |
|:---|:---|
| `skat config show` | Imprimir resumen de la configuraci贸n actual |
| `skat plugin list` | Listar herramientas y capacidades registradas |
| `skat plugin info <name>` | Mostrar detalles de herramienta o capacidad |
| `skat provider login <provider>` | Autenticaci贸n del proveedor |

</details>

---

<a id="multi-user"></a>
### 馃懃 Multiusuario 鈥?Despliegues compartidos con espacios de trabajo por usuario

<div align="center">
<img src="../../assets/figs/dt-multi-user.png" alt="Multi-User" width="800">
</div>

Activa la autenticaci贸n y Skat se convierte en un despliegue multitenant con **espacios de trabajo aislados por usuario** y **recursos curados por el administrador**. La primera persona en registrarse se convierte en el administrador y configura modelos, claves API y bases de conocimiento en nombre de todos los dem谩s.

**Inicio r谩pido (5 pasos):**

```bash
# 1. Habilita la autenticaci贸n en data/user/settings/auth.json:
#    {"enabled": true, "token_expire_hours": 24, "cookie_secure": false}

# 2. Reinicia el stack web.
skat start

# 3. Abre http://localhost:3782/register y crea la primera cuenta.
#    El primer registro es el 煤nico p煤blico; ese usuario se convierte en admin
#    y el endpoint /register se cierra autom谩ticamente despu茅s.

# 4. Como admin, navega a /admin/users 鈫?"Add user" para aprovisionar compa帽eros.

# 5. Para cada usuario, haz clic en el icono de deslizador 鈫?asigna perfiles LLM,
#    bases de conocimiento y skills. Guardar.
```

**Lo que ve el administrador:**

- **P谩gina completa de Settings** en `/settings` 鈥?gestiona proveedores LLM / embeddings / b煤squeda, claves API, cat谩logos de modelos y "Apply" en tiempo de ejecuci贸n.
- **Gesti贸n de usuarios** en `/admin/users` 鈥?crear, promover, degradar y eliminar cuentas.
- **Editor de concesiones** 鈥?para cada usuario no administrador, elige los perfiles de modelos, bases de conocimiento y skills que pueden usar. Las concesiones llevan **solo IDs l贸gicos**; las claves API nunca cruzan el l铆mite de concesi贸n.
- **Registro de auditor铆a** 鈥?cada cambio de concesi贸n se a帽ade a `multi-user/_system/audit/usage.jsonl`.

**Lo que obtienen los usuarios ordinarios:**

- **Espacio de trabajo aislado** bajo `multi-user/<uid>/` 鈥?su propio historial de chat (`chat_history.db`), memoria, notebooks y bases de conocimiento personales.
- **Acceso de solo lectura** a las bases de conocimiento y skills asignados por el admin.
- **P谩gina de Settings redactada** 鈥?solo tema, idioma y un resumen de los modelos concedidos.
- **LLM con 谩mbito** 鈥?los turnos de chat se enrutan a trav茅s del modelo asignado por el admin.

**Esquema del espacio de trabajo:**

```
multi-user/
鈹溾攢鈹� _system/
鈹?  鈹溾攢鈹� auth/users.json          # Credenciales hasheadas, roles
鈹?  鈹溾攢鈹� auth/auth_secret         # Secreto de firma JWT (autogenerado)
鈹?  鈹溾攢鈹� grants/<uid>.json        # Concesiones de recursos por usuario (gestionadas por admin)
鈹?  鈹斺攢鈹� audit/usage.jsonl        # Registro de auditor铆a
鈹斺攢鈹� <uid>/
    鈹溾攢鈹� user/
    鈹?  鈹溾攢鈹� chat_history.db
    鈹?  鈹溾攢鈹� settings/interface.json
    鈹?  鈹斺攢鈹� workspace/{chat,co-writer,book,...}
    鈹溾攢鈹� memory/{SUMMARY.md,PROFILE.md}
    鈹斺攢鈹� knowledge_bases/...
```

**Referencia de configuraci贸n:**

| Ajuste | Requerido | Descripci贸n |
|:---|:---|:---|
| `data/user/settings/auth.json: enabled` | S铆 | Establece `true` para habilitar la autenticaci贸n multiusuario. Predeterminado `false` (modo mono-usuario). |
| `multi-user/_system/auth/auth_secret` | Recomendado | Secreto de firma JWT. Se genera autom谩ticamente en el primer inicio autenticado si falta. |
| `data/user/settings/auth.json: token_expire_hours` | No | Tiempo de vida del JWT; predeterminado `24`. |
| `data/user/settings/auth.json: username/password_hash` | No | Credencial de arranque opcional para un solo usuario sin cabeza. |
| `data/user/settings/system.json` | No | `skat start` deriva las banderas de autenticaci贸n del frontend desde la configuraci贸n en tiempo de ejecuci贸n. |

> 鈿狅笍 **El modo PocketBase (`integrations.pocketbase_url` configurado) es solo para un 煤nico usuario.** Los despliegues multiusuario deben mantener `integrations.pocketbase_url` en blanco y usar el backend predeterminado JSON/SQLite.

> 鈿狅笍 **Recomendaci贸n de proceso 煤nico.** La promoci贸n del primer usuario a administrador est谩 protegida por un `threading.Lock` en proceso. Los despliegues con m煤ltiples trabajadores deben aprovisionar el primer administrador sin conexi贸n o respaldar el almac茅n de usuarios con un sistema externo.

<a id="community"></a>
## 馃寪 Comunidad y ecosistema

Skat est谩 construido sobre los hombros de proyectos de c贸digo abierto excepcionales:

| Proyecto | Rol en Skat |
|:---|:---|
| [**nanobot**](https://github.com/ldcr6/nanobot) | Motor de agente ultraligero que impulsa TutorBot |
| [**LlamaIndex**](https://github.com/run-llama/llama_index) | Pipeline RAG y columna vertebral de indexaci贸n de documentos |
| [**ManimCat**](https://github.com/Wing900/ManimCat) | Generaci贸n de animaciones matem谩ticas impulsada por IA para Math Animator |

**Del ecosistema ldcr6:**

| [鈿?LightRAG](https://github.com/ldcr6/LightRAG) | [馃 AutoAgent](https://github.com/ldcr6/AutoAgent) | [馃敩 AI-Researcher](https://github.com/ldcr6/AI-Researcher) | [馃К nanobot](https://github.com/ldcr6/nanobot) |
|:---:|:---:|:---:|:---:|
| RAG Simple y R谩pido | Framework de Agentes Sin C贸digo | Investigaci贸n Automatizada | Agente de IA Ultraligero |


## 馃 Contribuciones

<div align="center">

Esperamos que Skat sea un regalo para la comunidad. 馃巵

<a href="https://github.com/ldcr6/Skat/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=ldcr6/Skat&max=999" alt="Contributors" />
</a>

</div>

Consulta [CONTRIBUTING.md](../../CONTRIBUTING.md) para obtener pautas sobre c贸mo configurar tu entorno de desarrollo, est谩ndares de c贸digo y flujo de trabajo de pull requests.

## 猸?Historial de estrellas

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

[猸?Danos una estrella](https://github.com/ldcr6/Skat/stargazers) 路 [馃悰 Reportar un error](https://github.com/ldcr6/Skat/issues) 路 [馃挰 Discusiones](https://github.com/ldcr6/Skat/discussions)

---

Licenciado bajo [Apache License 2.0](../../LICENSE).

<p>
  <img src="https://visitor-badge.laobi.icu/badge?page_id=ldcr6.Skat&style=for-the-badge&color=00d4ff" alt="Views">
</p>

</div>
