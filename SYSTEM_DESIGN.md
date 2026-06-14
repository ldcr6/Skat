# 基于 Skat 的多智能体个性化学习系统 - 技术设计方案

## 一、赛题要求 → Skat 能力映射

| 赛题要求 | Skat 已有能力 | 需要扩展 |
|---------|-------------------|---------|
| 多智能体架构(≥5个) | Capability + Tool 两层插件模型 | 新增 5 个专用 Capability |
| 学生画像(≥6维度) | Memory 三层存储(L1/L2/L3) | 新增画像 Schema + 抽取 Agent |
| 文档生成 | Chat + RAG + Markdown | 新增文档生成 Capability |
| 思维导图生成 | Visualize(SVG/Chart.js/Mermaid) | 已有,扩展 Mermaid 模板 |
| 题目生成 | Deep Question(已有) | 扩展题型 Schema |
| 视频/动画生成 | Math Animator(Manim) | 新增 SeeDance 对接 |
| 代码实操案例 | Code Execution Tool(沙箱) | 扩展为代码实操 Capability |
| 学习路径规划 | 无 | 新增路径规划 Capability |
| 智能辅导 | Chat + RAG + Agentic Loop | 已有,扩展画像感知 |
| 学习效果评估 | 无 | 新增评估 Capability ⭐ |
| 防幻觉+内容安全 | RAG 检索溯源 | 新增校验+过滤 Tool |
| 讯飞工具优先 | 无(支持 OpenAI 兼容 API) | 新增讯飞 Provider 适配 |

**结论:Skat 覆盖约 55% 的基础能力,需要扩展约 45% 的教育专用功能。**

---

## 二、系统总体架构

```
┌─────────────────────────────────────────────────────────────────────┐
│                        前端层 (Vue 3 / React)                        │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐  │
│  │ 对话界面  │ │ 画像面板  │ │ 资源中心  │ │ 路径地图  │ │ 学习仪表盘│  │
│  └────┬─────┘ └────┬─────┘ └────┬─────┘ └────┬─────┘ └────┬─────┘  │
│       └────────────┴────────────┴────────────┴────────────┘         │
│                              │ WebSocket / REST                     │
├──────────────────────────────┼──────────────────────────────────────┤
│                        编排层 (Orchestrator)                         │
│  ┌───────────────────────────────────────────────────────────────┐  │
│  │              EduOrchestrator (新增,基于 ChatOrchestrator)      │  │
│  │   ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐            │  │
│  │   │ 路由分发  │ │ 上文注入  │ │ 画像感知  │ │ 任务编排  │           │  │
│  │   └─────────┘ └─────────┘ └─────────┘ └─────────┘            │  │
│  └───────────────────────────────────────────────────────────────┘  │
│                              │                                      │
├──────────────────────────────┼──────────────────────────────────────┤
│                   Agent 能力层 (Capabilities)                        │
│                                                                      │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐                   │
│  │ ProfileAgent │ │ DocGenAgent │ │ QuizGenAgent │                  │
│  │ 画像构建      │ │ 文档生成      │ │ 题目生成      │                  │
│  └─────────────┘ └─────────────┘ └─────────────┘                   │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐                   │
│  │ MediaAgent  │ │ CodeAgent   │ │ PathAgent   │                   │
│  │ 多模态生成    │ │ 代码实操      │ │ 路径规划      │                  │
│  └─────────────┘ └─────────────┘ └─────────────┘                   │
│  ┌─────────────┐ ┌─────────────┐                                  │
│  │ TutorAgent  │ │  EvalAgent  │  ← 两个加分项 Agent               │
│  │ 智能辅导      │ │ 学习效果评估  │                                  │
│  └─────────────┘ └─────────────┘                                  │
│                                                                      │
├──────────────────────────────┼──────────────────────────────────────┤
│                     工具层 (Tools)                                    │
│  ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐           │
│  │ RAG    │ │WebSearch│ │CodeExec│ │SeeDance│ │iFlytek │           │
│  └────────┘ └────────┘ └────────┘ └────────┘ └────────┘           │
│  ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐                      │
│  │Markmap │ │Manim   │ │Paper   │ │Memory  │                      │
│  └────────┘ └────────┘ └────────┘ └────────┘                      │
│  ┌────────┐ ┌────────┐                                            │
│  │FactChk │ │Safety  │  ← 防幻觉 + 内容安全                        │
│  └────────┘ └────────┘                                            │
│                                                                      │
├──────────────────────────────┼──────────────────────────────────────┤
│                     数据层                                            │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐              │
│  │PostgreSQL│ │ ChromaDB │ │  Redis   │ │   OSS    │              │
│  │用户/画像  │ │向量检索   │ │缓存/会话  │ │多媒体文件 │              │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘              │
│  ┌──────────────────────────────────────────┐                      │
│  │ PocketBase (Skat 内置,保留用于 auth) │                      │
│  └──────────────────────────────────────────┘                      │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 三、8 个 Agent 详细设计

### Agent 1:ProfileAgent(画像构建)

**职责:** 通过对话自动抽取学生特征,构建 ≥6 维度画像,支持增量更新。

**画像 Schema:**

```json
{
  "profile_id": "stu_2024001",
  "dimensions": {
    "major": "计算机科学与技术",           // 专业
    "grade": "大二",                       // 年级
    "knowledge_level": {                   // 知识基础(分级)
      "高等数学": "B",
      "数据结构": "A",
      "机器学习": "C"
    },
    "learning_style": "visual",            // 学习风格:visual/reading/hands-on/auditory
    "goals": ["考研", "竞赛"],              // 学习目标
    "weak_points": ["概率论", "线性代数"],  // 薄弱点
    "time_preference": "evening",          // 时间偏好
    "cognitive_style": "global",           // 认知风格:sequential/global
    "pace": "moderate",                    // 学习节奏:fast/moderate/slow
    "interests": ["深度学习", "NLP"]       // 兴趣方向
  },
  "updated_at": "2026-06-04T12:00:00Z",
  "conversation_count": 15
}
```

**实现方式:**
- 扩展 Skat 的 Memory L3 层存储画像
- 基于 `BaseCapability` 实现,stages: `["extracting", "analyzing", "updating"]`
- 使用讯飞星火做结构化抽取(few-shot prompt + JSON 输出)
- 每轮对话后增量更新,而非全量重建

**Skat 对接点:**
```python
class ProfileCapability(BaseCapability):
    manifest = CapabilityManifest(
        name="profile",
        description="构建和更新学生画像(≥6维度)",
        stages=["extracting", "analyzing", "updating"],
        tools_used=["rag", "read_memory", "write_memory"],
    )
```

---

### Agent 2:DocGenAgent(文档生成)

**职责:** 根据知识点和学生画像生成个性化讲解文档。

**生成内容:**
- Markdown 格式专业讲解文档
- 包含:概念定义、原理推导、案例分析、图表、总结
- 根据画像调整难度和风格(如 visual 学习者多图解)

**Skat 对接点:**
- 复用 Chat Capability 的 LLM 调用链
- 复用 RAG 检索课程知识库
- 新增 `doc_gen` Capability,stages: `["planning", "drafting", "reviewing"]`
- 输出存入 Skat 的 Notebook 系统

```python
class DocGenCapability(BaseCapability):
    manifest = CapabilityManifest(
        name="doc_gen",
        description="生成个性化课程讲解文档",
        stages=["planning", "drafting", "reviewing"],
        tools_used=["rag", "web_search", "write_note"],
    )
```

---

### Agent 3:QuizGenAgent(题目生成)

**职责:** 生成多类型、多难度练习题。

**题目类型 Schema:**

```json
{
  "question_types": [
    "multiple_choice",    // 选择题
    "fill_in_blank",      // 填空题
    "true_false",         // 判断题
    "short_answer",       // 简答题
    "coding",             // 编程题
    "case_analysis"       // 案例分析
  ],
  "difficulty": ["easy", "medium", "hard"],
  "adaptive": true  // 根据画像薄弱点重点出题
}
```

**Skat 对接点:**
- **直接复用 Skat 的 `deep_question` Capability**
- 扩展题目类型 Schema(已有选择/填空/编程,补充判断/简答/案例)
- 增加画像感知:根据 `weak_points` 调整题目分布
- 增加难度自适应:根据 `knowledge_level` 调整

```python
# 扩展已有 DeepQuestionCapability,增加画像感知
# 修改 skat/capabilities/deep_question.py 的 QuestionPipeline
# 在 planning 阶段注入画像上下文
```

---

### Agent 4:MediaAgent(多模态资源生成)

**职责:** 生成思维导图、教学视频/动画、配图。

**资源类型矩阵:**

| 资源类型 | 工具 | Skat 支持情况 |
|---------|------|-------------------|
| 思维导图 | Markmap | ✅ Visualize Capability 已支持 Mermaid |
| 教学动画 | Manim | ✅ Math Animator Capability 已支持 |
| 教学视频 | SeeDance | ❌ 需新增 |
| 数字人讲解 | D-ID/HeyGen | ❌ 需新增 |
| 配图 | Stable Diffusion | ❌ 需新增 |
| SVG 图解 | 内置 | ✅ Visualize 已支持 |

**新增 SeeDance 对接 Tool:**

```python
class SeeDanceTool(BaseTool):
    def get_definition(self) -> ToolDefinition:
        return ToolDefinition(
            name="seedance",
            description="使用 SeeDance 生成教学视频/动画",
            parameters=[
                ToolParameter(name="prompt", type="string", description="视频描述"),
                ToolParameter(name="duration", type="integer", description="时长(秒)", required=False),
                ToolParameter(name="style", type="string", description="风格",
                             enum=["educational", "whiteboard", "animation"]),
            ],
        )

    async def execute(self, **kwargs) -> ToolResult:
        # 调用讯飞 SeeDance API
        ...
```

**Skat 对接点:**
- Visualize Capability 扩展,增加 `render_type` 选项(见Dance/配图)
- Math Animator 保持不变
- 新增 `media_gen` Capability 做统一编排

---

### Agent 5:CodeAgent(代码实操)

**职责:** 生成可运行的代码示例和实操案例。

**Skat 对接点:**
- **直接复用 `code_execution` Tool**(已有沙箱执行能力)
- 新增 `code_practice` Capability,stages: `["analyzing", "generating", "executing", "explaining"]`
- 输出包含:代码、注释、运行结果、知识点解释
- 支持 Python/C/Java/JavaScript

```python
class CodePracticeCapability(BaseCapability):
    manifest = CapabilityManifest(
        name="code_practice",
        description="生成并执行代码实操案例",
        stages=["analyzing", "generating", "executing", "explaining"],
        tools_used=["code_execution", "rag", "web_search"],
    )
```

---

### Agent 6:PathAgent(路径规划)

**职责:** 根据学生画像和学习目标,规划个性化学习路径。

**路径输出 Schema:**

```json
{
  "learning_path": {
    "title": "机器学习入门路径",
    "target": "掌握机器学习基础算法",
    "estimated_hours": 40,
    "phases": [
      {
        "phase": 1,
        "title": "数学基础补强",
        "reason": "画像显示线性代数薄弱",
        "resources": ["doc:线性代数复习", "quiz:矩阵运算", "video:向量空间"],
        "checkpoint": "能独立完成矩阵运算"
      },
      {
        "phase": 2,
        "title": "机器学习核心概念",
        "resources": ["doc:监督学习", "code:线性回归实现", "quiz:概念检测"],
        "checkpoint": "能解释偏差-方差权衡"
      }
    ]
  }
}
```

**Skat 对接点:**
- 新增 `path_planning` Capability,stages: `["analyzing_profile", "mapping_knowledge", "planning", "presenting"]`
- 使用讯飞星火 X1.5(推理模型)做路径规划
- 结合 RAG 检索课程知识图谱
- 路径结果存入 Memory L2

---

### Agent 7:TutorAgent(智能辅导)

**职责:** 实时答疑,提供多模态解答。

**Skat 对接点:**
- **直接复用 Chat Capability**(已是 agentic loop)
- 增强:注入学生画像上下文,实现个性化回答
- 增强:自动关联学习路径当前位置
- 复用 RAG、web_search、code_execution 等工具

**实现:不新建 Capability,而是在 Orchestrator 层增强 Chat 的上下文注入。**

---

### Agent 8:EvalAgent(学习效果评估)⭐ 加分项

**职责:** 跟踪学习行为,多维度评估学习效果,动态调整学习策略。

**评估维度:**

```json
{
  "evaluation": {
    "student_id": "stu_2024001",
    "dimensions": {
      "knowledge_mastery": {
        "score": 0.72,
        "breakdown": { "高等数学": 0.85, "线性代数": 0.58, "概率论": 0.65 },
        "trend": "improving"
      },
      "practice_performance": {
        "total_questions": 120,
        "correct_rate": 0.75,
        "avg_difficulty": "medium",
        "weak_question_types": ["证明题", "应用题"]
      },
      "engagement": {
        "total_study_minutes": 1840,
        "sessions_count": 24,
        "avg_session_minutes": 77,
        "resource_completion_rate": 0.68,
        "preferred_time": "evening"
      },
      "learning_efficiency": {
        "knowledge_gain_per_hour": 0.12,
        "recommended_pace": "moderate",
        "suggested_break": "每45分钟休息10分钟"
      }
    },
    "recommendations": [
      "线性代数薄弱,建议优先复习矩阵运算",
      "证明题正确率低,建议增加专项练习",
      "学习效率在晚间最高,建议安排重难点在此时段"
    ]
  }
}
```

**数据来源:**
- 学习行为事件表(view/complete/quiz_result/ask_question)
- 对话记录中的问答质量
- 题目测试得分和答题时间
- 资源使用情况(看完/跳过/重看)

**Skat 对接点:**
- 新增 `learning_eval` Capability,stages: `["collecting", "analyzing", "recommending"]`
- 使用讯飞星火做数据分析和建议生成
- 评估结果写入 Memory L2,影响后续画像和路径推荐

```python
class EvalCapability(BaseCapability):
    manifest = CapabilityManifest(
        name="learning_eval",
        description="多维度学习效果评估与策略调整",
        stages=["collecting", "analyzing", "recommending"],
        tools_used=["rag", "read_memory", "write_memory"],
    )
```

**与路径规划联动:**
```
学习行为数据 → EvalAgent 评估 → 发现薄弱点
    → 更新画像(ProfileAgent)
    → 调整路径(PathAgent)
    → 推送针对性资源(DocGen/QuizGen)
```

---

## 四、防幻觉与内容安全机制

赛题明确要求「完善的防幻觉与内容安全过滤机制」,这是评分硬指标。

### 4.1 防幻觉策略(三层防线)

```
用户提问
    │
    ▼
┌─────────────────────────────────────────┐
│ 第一层:RAG 锚定(Skat 已有能力)    │
│ - 所有知识性回答必须经过 RAG 检索          │
│ - 无检索结果时明确告知「课程资料中未找到」    │
│ - 禁止 LLM 凭空编造学术内容               │
└──────────────────┬──────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────┐
│ 第二层:输出校验(新增 Tool)              │
│ - FactCheckTool:对生成内容做事实性校验     │
│ - 对比 RAG 原文,标注置信度               │
│ - 低置信度内容自动加 disclaimer             │
└──────────────────┬──────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────┐
│ 第三层:安全过滤(新增 Tool)              │
│ - ContentSafetyTool:敏感词 + 分类器       │
│ - 过滤政治敏感、色情、暴力等违规内容         │
│ - 学术内容误判保护(如生物/医学术语)        │
└─────────────────────────────────────────┘
```

### 4.2 实现方案

```python
class FactCheckTool(BaseTool):
    """对生成内容做事实性校验,对比 RAG 检索原文"""
    def get_definition(self) -> ToolDefinition:
        return ToolDefinition(
            name="fact_check",
            description="校验生成内容的事实准确性,对比知识库原文",
            parameters=[
                ToolParameter(name="claim", type="string", description="待校验的内容"),
                ToolParameter(name="kb_name", type="string", description="知识库名"),
            ],
        )

    async def execute(self, **kwargs) -> ToolResult:
        # 1. RAG 检索相关原文
        # 2. LLM 对比 claim vs 原文,输出置信度
        # 3. 返回校验结果 + 置信度 + 来源引用
        ...

class ContentSafetyTool(BaseTool):
    """内容安全过滤"""
    def get_definition(self) -> ToolDefinition:
        return ToolDefinition(
            name="content_safety",
            description="检查内容是否包含敏感或违规信息",
            parameters=[
                ToolParameter(name="content", type="string", description="待检查内容"),
            ],
        )

    async def execute(self, **kwargs) -> ToolResult:
        # 1. 讯飞内容安全 API(如可用)
        # 2. 本地敏感词库匹配
        # 3. 学术术语白名单保护
        # 4. 返回 safe/unsafe + 原因
        ...
```

### 4.3 系统 Prompt 层防幻觉

在所有 Agent 的系统 Prompt 中注入防幻觉指令:

```yaml
# skat_extensions/prompts/anti_hallucination.yaml
rules:
  - 任何学术知识点必须基于 RAG 检索结果回答,不得编造
  - 无法确认的内容必须标注「此内容为 AI 推断,建议查阅教材确认」
  - 引用必须标明来源(教材页码/章节)
  - 数学公式必须经过验证,不得给出错误推导
  - 代码必须经过沙箱执行验证,附带运行结果
```

### 4.4 技术选型

| 组件 | 方案 | 来源 |
|------|------|------|
| RAG 检索 | Skat LlamaIndex RAG | 已有 |
| 事实校验 | LLM 对比 + 置信度评分 | 新增 Tool |
| 内容安全 | 讯飞内容安全 API + 本地规则 | 新增 Tool |
| 学术术语保护 | 白名单 + 领域词典 | 配置文件 |
| 引用溯源 | RAG 检索结果附带 source 字段 | Skat 已有 |

---

## 五、前端交互细化

### 5.1 流式输出实现

Skat 的 WebSocket API 原生支持流式推送,前端需做:

```javascript
// ChatWindow.vue 核心逻辑
const ws = new WebSocket('ws://server:8001/api/v1/ws');

ws.onmessage = (event) => {
  const data = JSON.parse(event.data);

  switch (data.type) {
    case 'stream_delta':
      // 流式追加文本
      currentMessage.content += data.delta;
      break;
    case 'stage_update':
      // Agent 阶段状态更新
      agentStatus[data.agent] = data.stage; // thinking/acting/responding
      break;
    case 'tool_call':
      // 工具调用可视化
      toolCalls.push({ name: data.tool, status: 'running' });
      break;
    case 'tool_result':
      // 工具返回结果
      toolCalls.find(t => t.name === data.tool).status = 'done';
      break;
    case 'capability_result':
      // Capability 完成,附带结构化结果
      handleCapabilityResult(data.result);
      break;
  }
};
```

### 5.2 多 Agent 协作状态展示

```
┌──────────────────────────────────────────┐
│ 🤖 多智能体协作中...                       │
│                                           │
│  📊 ProfileAgent    ✅ 画像已加载           │
│  🔍 TutorAgent      🔄 正在分析问题...      │
│  📄 DocGenAgent     ⏳ 等待中              │
│  🧮 QuizGenAgent    ⏳ 等待中              │
│  🎨 MediaAgent      ⏳ 等待中              │
│                                           │
│  [展开查看详细过程 ▼]                      │
└──────────────────────────────────────────┘
```

### 5.3 多模态内容卡片化

| 内容类型 | 卡片样式 | 交互 |
|---------|---------|------|
| 文档 | 📄 标题 + 摘要 + 展开按钮 | 点击展开全文,支持下载 |
| 思维导图 | 🗺️ 内嵌 Markmap 渲染 | 可缩放、可拖拽、可导出 PNG |
| 题目 | 📝 题目卡片 + 答题区 | 做题 → 提交 → 显示解析 |
| 视频 | 🎬 缩略图 + 播放按钮 | 内嵌播放器 |
| 代码 | 💻 代码块 + 运行按钮 | 一键运行,显示输出 |
| 评估报告 | 📊 雷达图 + 建议列表 | 可展开详情 |

### 5.4 生成进度追踪

```
┌──────────────────────────────────────────┐
│ 📄 正在生成「傅里叶变换讲解文档」...        │
│                                           │
│  ████████████████░░░░░░░░  65%            │
│                                           │
│  ✅ 检索知识库(3篇相关文档)               │
│  ✅ 分析学生画像(visual 学习风格)          │
│  🔄 生成文档内容...                        │
│  ⏳ 格式化与校验                           │
│                                           │
│  预计剩余:~30秒                           │
└──────────────────────────────────────────┘
```

实现:利用 Skat StreamBus 的 `stage` 事件,前端实时渲染进度。

---

## 六、讯飞工具集成方案

赛题要求"优先使用科大讯飞相关工具"。Skat 支持 OpenAI 兼容 API,讯飞星火也提供 OpenAI 兼容端点。

### 4.1 讯飞星火 LLM 接入

```json
// data/user/settings/model_catalog.json 新增
{
  "providers": {
    "xunfei_spark": {
      "name": "讯飞星火",
      "base_url": "https://spark-api-open.xf-yun.com/v1",
      "api_key": "YOUR_XUNFEI_API_KEY",
      "models": {
        "spark-x2": {
          "display_name": "星火 X2",
          "max_tokens": 8192,
          "use_for": ["chat", "profile", "doc_gen", "quiz"]
        },
        "spark-x1.5": {
          "display_name": "星火 X1.5 (推理)",
          "max_tokens": 8192,
          "use_for": ["path_planning", "deep_solve"]
        }
      }
    }
  }
}
```

### 4.2 讯飞多模态能力对接

| 讯飞能力 | 对接方式 | 用途 |
|---------|---------|------|
| 星火 X2/4.0 Turbo | OpenAI 兼容 API | 核心 LLM |
| 星火 X1.5 | OpenAI 兼容 API | 复杂推理 |
| SeeDance | HTTP API(新增 Tool) | 视频生成 |
| 语音合成 | HTTP API(新增 Tool) | 语音讲解 |
| OCR | HTTP API(新增 Tool) | 图片文字识别 |

### 4.3 讯飞 Provider 适配层

```python
# skat/services/llm/providers/xunfei.py
"""讯飞星火 Provider 适配器"""

class XunfeiSparkProvider:
    """讯飞星火 OpenAI 兼容适配"""

    def __init__(self, api_key: str, base_url: str):
        self.client = AsyncOpenAI(
            api_key=api_key,
            base_url=base_url,
        )

    async def chat(self, messages, model="spark-x2", **kwargs):
        # 直接走 OpenAI 兼容协议
        response = await self.client.chat.completions.create(
            model=model,
            messages=messages,
            stream=True,
            **kwargs,
        )
        async for chunk in response:
            yield chunk
```

---

## 七、EduOrchestrator - 编排层设计

在 Skat 的 `ChatOrchestrator` 之上新增教育专用编排器。

```python
# skat_edu/orchestrator.py

class EduOrchestrator:
    """
    教育场景编排器:
    1. 接收学生消息
    2. 加载学生画像
    3. 根据意图路由到对应 Capability
    4. 注入画像上下文
    5. 编排多 Agent 协作
    """

    CAPABILITY_ROUTES = {
        "学习辅导": "chat",           # → TutorAgent
        "帮我解题": "deep_solve",      # → Skat 已有
        "生成文档": "doc_gen",         # → DocGenAgent
        "出几道题": "deep_question",   # → QuizGenAgent(扩展)
        "做思维导图": "visualize",     # → MediaAgent
        "生成视频": "media_gen",       # → MediaAgent(新增)
        "写代码": "code_practice",     # → CodeAgent
        "规划学习路径": "path_planning", # → PathAgent
        "研究课题": "deep_research",   # → Skat 已有
        "更新画像": "profile",         # → ProfileAgent
        "学习评估": "learning_eval",    # → EvalAgent
        "评估效果": "learning_eval",    # → EvalAgent
    }

    async def route_and_run(self, context: UnifiedContext, stream: StreamBus):
        # 1. 加载画像
        profile = await self.load_profile(context.user_id)
        context.metadata["student_profile"] = profile

        # 2. 意图识别(用 LLM 或规则匹配)
        intent = await self.classify_intent(context.message)

        # 3. 路由到 Capability
        capability_name = self.CAPABILITY_ROUTES.get(intent, "chat")
        capability = self.registry.get(capability_name)

        # 4. 注入画像上下文
        context.system_prompt = self.inject_profile(
            capability.manifest.name,
            profile
        )

        # 5. 执行
        await capability.run(context, stream)
```

---

## 八、多 Agent 协作流程示例

**场景:学生说"我想学机器学习,帮我做个学习计划"**

```
学生消息
    │
    ▼
EduOrchestrator
    │
    ├─→ ProfileAgent: 加载/更新画像
    │     └─ 发现:机器学习基础=薄弱,线性代数=C级
    │
    ├─→ PathAgent: 规划学习路径
    │     └─ 输入:画像 + 课程知识图谱
    │     └─ 输出:4阶段路径(数学补强→基础→实践→进阶)
    │
    ├─→ DocGenAgent: 生成第一阶段文档
    │     └─ 输出:线性代数复习文档(适配 visual 学习风格)
    │
    ├─→ QuizGenAgent: 生成诊断测试题
    │     └─ 输出:10道线性代数题(覆盖薄弱点)
    │
    └─→ MediaAgent: 生成思维导图
          └─ 输出:机器学习知识体系 Mermaid 图

    汇总 → 流式推送给学生
```

**Skat 实现:**
- 利用 `auto` Capability 的 `analyzing → delegating → synthesizing` 流程
- `auto` 会自动分析任务并委派给合适的子 Capability
- 扩展 `auto` 的路由表,增加教育场景的路由规则

---

## 九、前端设计

### 7.1 核心页面

```
┌─────────────────────────────────────────────────────┐
│  首页(学习仪表盘)                                    │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐   │
│  │ 学习进度     │ │ 今日任务     │ │ 画像概览     │   │
│  │ ████████░░  │ │ 完成3/5题   │ │ 6维度雷达图  │   │
│  │ 80%         │ │ 阅读文档    │ │              │   │
│  └─────────────┘ └─────────────┘ └─────────────┘   │
│                                                      │
│  ┌───────────────────────────────────────────────┐  │
│  │ 学习路径地图                                    │  │
│  │ Phase 1 ✅ → Phase 2 🔵 → Phase 3 ⬜ → Phase 4 │  │
│  └───────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│  AI 对话页                                            │
│  ┌───────────────────────────────┐ ┌─────────────┐  │
│  │                               │ │ 画像面板     │  │
│  │  [对话区域]                    │ │ 专业: 计算机 │  │
│  │  学生: 解释一下梯度下降        │ │ 等级: B     │  │
│  │  AI: [流式输出...]             │ │ 薄弱点: ... │  │
│  │                               │ │             │  │
│  │  [Agent 协作状态]              │ │ 推荐资源     │  │
│  │  📄 文档Agent: 生成中...       │ │ - 线代复习   │  │
│  │  🧮 题库Agent: 等待中         │ │ - 梯度下降   │  │
│  │  🎨 可视化Agent: 等待中       │ │             │  │
│  │                               │ │             │  │
│  ├───────────────────────────────┤ └─────────────┘  │
│  │ [输入框]  [发送] [解题] [出题] [研究]              │  │
│  └───────────────────────────────────────────────────┘│
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│  资源中心                                             │
│  ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐     │
│  │ 文档  │ │ 导图  │ │ 题目  │ │ 视频  │ │ 代码  │     │
│  └──────┘ └──────┘ └──────┘ └──────┘ └──────┘     │
│  [资源列表,按课程/类型/时间筛选]                       │
└─────────────────────────────────────────────────────┘
```

### 7.2 技术选型

- **框架:** Vue 3 + TypeScript(或 React,看你熟悉哪个)
- **UI 库:** Ant Design Vue / Element Plus
- **Markdown 渲染:** markdown-it + highlight.js
- **思维导图:** markmap(已有 Skat Visualize 支持)
- **视频播放:** video.js
- **图表:** ECharts(画像雷达图、学习进度)
- **实时通信:** WebSocket(对接 Skat `/api/v1/ws`)

---

## 十、数据库设计

### 8.1 PostgreSQL 表结构

```sql
-- 学生表(扩展 Skat PocketBase 用户)
CREATE TABLE students (
    id UUID PRIMARY KEY,
    pocketbase_id VARCHAR(64) UNIQUE,  -- 关联 Skat 用户
    name VARCHAR(100),
    major VARCHAR(100),
    grade VARCHAR(20),
    created_at TIMESTAMP DEFAULT NOW()
);

-- 学生画像表
CREATE TABLE student_profiles (
    id UUID PRIMARY KEY,
    student_id UUID REFERENCES students(id),
    dimensions JSONB NOT NULL,  -- 6+维度画像数据
    version INTEGER DEFAULT 1,
    updated_at TIMESTAMP DEFAULT NOW()
);

-- 学习资源表
CREATE TABLE learning_resources (
    id UUID PRIMARY KEY,
    course_id VARCHAR(64),
    type VARCHAR(32),  -- doc/mindmap/quiz/video/code
    title TEXT,
    content JSONB,     -- 资源内容(Markdown/题目JSON/视频URL等)
    metadata JSONB,    -- 难度、标签、关联知识点
    generated_by VARCHAR(32),  -- 生成的Agent名称
    created_at TIMESTAMP DEFAULT NOW()
);

-- 学习路径表
CREATE TABLE learning_paths (
    id UUID PRIMARY KEY,
    student_id UUID REFERENCES students(id),
    course_id VARCHAR(64),
    path_data JSONB NOT NULL,  -- 路径详情
    current_phase INTEGER DEFAULT 1,
    progress FLOAT DEFAULT 0,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- 对话记录表(扩展 Skat session)
CREATE TABLE chat_logs (
    id UUID PRIMARY KEY,
    student_id UUID REFERENCES students(id),
    session_id VARCHAR(64),     -- Skat session ID
    capability VARCHAR(32),     -- 使用的Capability
    message TEXT,
    response TEXT,
    profile_updated BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT NOW()
);

-- 学习行为表(用于画像更新)
CREATE TABLE learning_events (
    id UUID PRIMARY KEY,
    student_id UUID REFERENCES students(id),
    event_type VARCHAR(32),  -- view/complete/quiz_result/ask_question
    resource_id UUID REFERENCES learning_resources(id),
    score FLOAT,
    duration_seconds INTEGER,
    metadata JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);
```

### 8.2 Skat 数据复用

| 数据 | Skat 存储 | 你的系统存储 |
|------|---------------|-------------|
| 用户 | PocketBase | PostgreSQL students + PocketBase 映射 |
| 对话 | Skat Session Store | PostgreSQL chat_logs(镜像) |
| 知识库 | Skat knowledge_bases/ | 保持 Skat 管理 |
| 笔记 | Skat Notebook | 保持 Skat 管理 |
| 画像 | 无 | PostgreSQL student_profiles |
| 路径 | 无 | PostgreSQL learning_paths |
| 资源 | 无 | PostgreSQL learning_resources |

---

## 十一、Docker 部署架构

```yaml
# docker-compose.yml
services:
  # ===== 你的教育系统 =====
  edu-backend:
    build: ./edu-backend
    ports:
      - "8080:8080"
    environment:
      SKAT_WS_URL: ws://skat:8001/api/v1/ws
      SKAT_API_URL: http://skat:8001
      DATABASE_URL: postgresql://edu:pass@postgres:5432/edu_db
      REDIS_URL: redis://redis:6379
      XUNFEI_API_KEY: ${XUNFEI_API_KEY}
    depends_on:
      - skat
      - postgres
      - redis

  edu-frontend:
    build: ./edu-frontend
    ports:
      - "3000:3000"

  # ===== Skat(已有配置) =====
  skat:
    image: skat:latest
    ports:
      - "8001:8001"
      - "3782:3782"
    volumes:
      - ./data/user:/app/data/user
      - ./data/memory:/app/data/memory
      - ./data/knowledge_bases:/app/data/knowledge_bases
    environment:
      XUNFEI_API_KEY: ${XUNFEI_API_KEY}

  pocketbase:
    image: ghcr.io/muchobien/pocketbase:latest
    ports:
      - "8090:8090"
    volumes:
      - ./data/pocketbase:/pb/pb_data

  # ===== 基础设施 =====
  postgres:
    image: postgres:16
    environment:
      POSTGRES_DB: edu_db
      POSTGRES_USER: edu
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - pgdata:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  chromadb:
    image: chromadb/chroma:latest
    ports:
      - "8000:8000"
    volumes:
      - chromadata:/chroma/chroma

volumes:
  pgdata:
  chromadata:
```

---

## 十二、项目目录结构

```
edu-system/
├── docker-compose.yml
├── .env                          # 环境变量(API Key 等)
│
├── edu-backend/                  # 你的教育系统后端
│   ├── app/
│   │   ├── main.py               # FastAPI 入口
│   │   ├── api/
│   │   │   ├── students.py       # 学生 CRUD
│   │   │   ├── profiles.py       # 画像 API
│   │   │   ├── resources.py      # 资源 API
│   │   │   ├── paths.py          # 路径 API
│   │   │   └── chat_proxy.py     # 对话代理(→ Skat)
│   │   ├── services/
│   │   │   ├── skat_client.py  # Skat WebSocket/HTTP 客户端
│   │   │   ├── profile_service.py   # 画像管理
│   │   │   └── path_service.py      # 路径管理
│   │   ├── models/               # SQLAlchemy 模型
│   │   └── schemas/              # Pydantic Schema
│   ├── requirements.txt
│   └── Dockerfile
│
├── edu-frontend/                 # 你的教育系统前端
│   ├── src/
│   │   ├── views/
│   │   │   ├── Dashboard.vue     # 仪表盘
│   │   │   ├── Chat.vue          # AI 对话
│   │   │   ├── Resources.vue     # 资源中心
│   │   │   ├── Profile.vue       # 画像查看
│   │   │   └── LearningPath.vue  # 路径地图
│   │   ├── components/
│   │   │   ├── ChatWindow.vue    # 对话窗口(WebSocket)
│   │   │   ├── ProfileRadar.vue  # 画像雷达图
│   │   │   ├── PathTimeline.vue  # 路径时间线
│   │   │   ├── MarkdownViewer.vue
│   │   │   ├── MindMapView.vue   # 思维导图
│   │   │   └── VideoPlayer.vue
│   │   └── stores/               # Pinia 状态管理
│   ├── package.json
│   └── Dockerfile
│
├── skat_extensions/         # Skat 扩展(新增 Capability/Tool)
│   ├── capabilities/
│   │   ├── profile.py            # ProfileAgent
│   │   ├── doc_gen.py            # DocGenAgent
│   │   ├── code_practice.py      # CodeAgent
│   │   ├── media_gen.py          # MediaAgent
│   │   ├── path_planning.py      # PathAgent
│   │   └── learning_eval.py      # EvalAgent
│   ├── tools/
│   │   ├── seedance.py           # SeeDance 对接
│   │   ├── xunfei_tts.py         # 讯飞语音合成
│   │   ├── xunfei_ocr.py         # 讯飞 OCR
│   │   ├── fact_check.py         # 事实校验 Tool
│   │   └── content_safety.py     # 内容安全过滤 Tool
│   └── orchestrator/
│       └── edu_orchestrator.py   # 教育编排器
│
└── data/
    ├── user/settings/            # Skat 配置
    ├── knowledge_bases/          # 课程知识库
    ├── memory/                   # Skat 记忆
    └── pocketbase/               # PocketBase 数据
```

---

## 十三、开发计划

| 阶段 | 内容 | 交付物 | 时间 |
|------|------|--------|------|
| **P0** | 环境搭建 | Skat Docker 运行 + 讯飞 API 接通 | 2 天 |
| **P1** | 基础对话 | edu-backend 代理 Skat WebSocket + 前端对话页 | 3 天 |
| **P2** | 画像系统 | ProfileAgent + 画像存储 + 画像雷达图前端 | 3 天 |
| **P3** | 资源生成 | DocGen/QuizGen/Media/Code 4个 Capability | 5 天 |
| **P4** | 路径规划 | PathAgent + 路径地图前端 | 3 天 |
| **P5** | 多Agent编排 | EduOrchestrator + auto路由 + 协作状态展示 | 3 天 |
| **P6** | 防幻觉+安全 | FactCheckTool + ContentSafetyTool + Prompt防护 | 2 天 |
| **P7** | 学习评估 | EvalAgent + 评估仪表盘前端 | 2 天 |
| **P8** | 多模态增强 | SeeDance 视频 + 思维导图 + 可视化 | 3 天 |
| **P9** | 联调打磨 | 端到端测试 + UI优化 + 部署文档 + 演示视频 | 3 天 |
| **合计** | | | **~28 天** |

---

## 十四、评分策略对应

| 评分维度(权重) | 我们的亮点 | 实现方式 |
|----------------|-----------|---------|
| **创新价值(35%)** | Agent 协作可视化 | 前端实时展示 8 个 Agent 的工作状态 |
| | 画像可解释性 | 雷达图 + "为什么推荐这个"的推理链 |
| | 跨模态一致性 | 同一知识点的文档/视频/题目内容对齐 |
| | 防幻觉三层防线 | RAG 锚定 + 事实校验 + 安全过滤 |
| **功能实现(45%)** | 画像 ≥6 维度 | 9 维度画像 Schema |
| | 资源 ≥5 类型 | 文档/导图/题目/视频/代码 = 5 种 |
| | 多智能体 ≥5 | 8 个专业 Agent(含 2 个加分项) |
| | 流式输出 + 进度追踪 | WebSocket 流式 + 阶段状态实时渲染 |
| | 智能辅导 ⭐ | TutorAgent + 画像个性化 |
| | 学习效果评估 ⭐ | EvalAgent + 评估报告 + 动态调整 |
| | 防幻觉+内容安全 | 三层防线 + 学术术语保护 |
| **文档(10%)** | 架构清晰 | 本文档 + 架构图 + 流程图 |
| **演示(10%)** | 完整流程演示 | 对话→画像→资源→路径→辅导→评估 |

---

## 十五、风险与应对

| 风险 | 应对 |
|------|------|
| Skat 升级导致扩展代码不兼容 | 锁定版本(v1.4.2),扩展代码独立目录,不侵入 Skat 源码 |
| 讯飞 API 额度不足 | 提前申请;备用方案用 DeepSeek/硅基流动 |
| SeeDance API 对接复杂 | 先用 Manim 动画替代,SeeDance 作为加分项 |
| 8 个 Agent 协作复杂度高 | 先用 `auto` Capability 自动路由,再逐步细化 |
| 前端开发量大 | 借鉴 Skat 的 Next.js 前端,复用组件 |

---

## 十六、开源项目与 AI 工具标注

赛题要求：「若开发过程中使用开源项目、前沿 AI 工具/框架，需在提交文档的显著位置标注名称、来源及相关协议要求」

| 项目/工具 | 用途 | 来源 | 协议 |
|----------|------|------|------|
| **Skat** | Agent 运行时底座 | [github.com/ldcr6/Skat](https://github.com/ldcr6/Skat) | Apache-2.0 |
| **LlamaIndex** | RAG 框架 | [github.com/run-llama/llama_index](https://github.com/run-llama/llama_index) | MIT |
| **FastAPI** | 后端 Web 框架 | [github.com/tiangolo/fastapi](https://github.com/tiangolo/fastapi) | MIT |
| **Vue 3** | 前端框架 | [github.com/vuejs/core](https://github.com/vuejs/core) | MIT |
| **PostgreSQL** | 关系数据库 | [postgresql.org](https://www.postgresql.org) | PostgreSQL License |
| **Redis** | 缓存 | [redis.io](https://redis.io) | SSPLv1 / RSALv2 |
| **ChromaDB** | 向量数据库 | [github.com/chroma-core/chroma](https://github.com/chroma-core/chroma) | Apache-2.0 |
| **PocketBase** | 轻量数据库+auth | [github.com/pocketbase/pocketbase](https://github.com/pocketbase/pocketbase) | MIT |
| **Markmap** | 思维导图渲染 | [github.com/markmap/markmap](https://github.com/markmap/markmap) | MIT |
| **Manim** | 数学动画引擎 | [github.com/ManimCommunity/manim](https://github.com/ManimCommunity/manim) | MIT |
| **讯飞星火大模型** | 核心 LLM | 科大讯飞 | 商用授权 |
| **SeeDance** | 视频生成 | 科大讯飞 | 商用授权 |
| **讯飞语音合成** | 语音讲解 | 科大讯飞 | 商用授权 |
| **AI 辅助开发工具** | 代码辅助 | Claude Code / Cursor 等 | 按各自协议 |

---

## 十七、课程知识库说明

赛题要求：「参赛团队需自行构造至少一门完整高校专业课程的初始知识库/文档集作为系统输入」

**选定课程：人工智能导论（CS-AI-101）**

| 章节 | 内容 | 知识点数 |
|------|------|----------|
| 1. 绪论 | AI 发展历史、研究领域、应用 | 8 |
| 2. 搜索算法 | BFS/DFS/A*、博弈搜索、约束满足 | 12 |
| 3. 知识表示 | 逻辑、产生式、语义网络、框架 | 10 |
| 4. 不确定推理 | 贝叶斯网络、模糊逻辑、证据理论 | 10 |
| 5. 机器学习 | 监督/无监督/强化学习基础 | 15 |
| 6. 深度学习 | 神经网络、CNN、RNN、Transformer | 15 |
| 7. 自然语言处理 | 词嵌入、序列模型、预训练语言模型 | 12 |
| 8. 计算机视觉 | 图像分类、目标检测、图像生成 | 10 |
| 9. 多智能体系统 | 博弈论、协作机制、通信协议 | 8 |
| 10. AI 伦理与安全 | 偏见、可解释性、安全对齐 | 6 |
| **合计** | | **106** |

**知识库构建方式：**
- 教材 PDF + 课件 PPT + 课堂笔记 → Skat RAG 索引
- 每章节配套：讲解文档 + 练习题 + 思维导图 + 代码示例
- 使用 Skat 的 `skat kb create` 命令批量导入

---

## 十八、总结

**核心策略：Skat 做底座，我们做上层建筑。**

- Skat 提供：LLM 调用、RAG、工具沙箱、会话管理、多用户 auth
- 我们新增：教育专用 Agent（6个）+ 画像系统 + 路径规划 + 防幻觉 + 学习评估 + 前端 + 讯飞对接
- 复用 Skat 已有：Chat、Deep Question、Visualize、Code Execution、Memory

**8 个 Agent 全景：**

| Agent | 类型 | 赛题对应 |
|-------|------|----------|
| ProfileAgent | 新增 | 对话式画像构建 |
| DocGenAgent | 新增 | 文档生成 |
| QuizGenAgent | 扩展 Deep Question | 题目生成 |
| MediaAgent | 扩展 Visualize | 思维导图/视频 |
| CodeAgent | 新增 | 代码实操案例 |
| PathAgent | 新增 | 学习路径规划 |
| TutorAgent | 增强 Chat | 智能辅导 ⭐ |
| EvalAgent | 新增 | 学习效果评估 ⭐ |

**开发重点不在“造轮子”，而在“组装+扩展”。**
