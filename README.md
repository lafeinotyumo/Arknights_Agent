# 💎 Arknights ReAct Vision Agent

基于大语言模型 (VLM) 与本地 OCR 融合的《明日方舟》指令驱动型自动化指挥体。

## 🌟 项目简介

本项目摆脱了传统自动化脚本死板的“坐标点击”模式，采用最前沿的 **ReAct (Reason + Act)** 智能体架构。通过接入 Qwen-VL-Max 视觉大模型作为“决策主脑”，并结合本地轻量级 RapidOCR 作为“执行双眼”，实现了一句话下达复杂连招指令、Agent 自主规划路径并精准执行的终极体验。

## 🚀 核心亮点 (Features)

* **指令驱动 (Instruction-Driven)**：支持自然语言复合指令输入（如：“进入终端打CE-4，点击开始行动”）。
* **动态工具调用 (Dynamic Tool Calling)**：封装了万能点击技能卡，主脑可自主决定点击屏幕上的任意文本，彻底告别海量重复代码。
* **状态机校验 (State Hallucination Proof)**：引入严格的 Chain-of-Thought (思维链) 与《罗德岛 UI 常识库》，彻底解决大模型“半途而废”与“视觉位置混淆”的痛点。
* **物理兜底协议 (Fallback Mechanism)**：针对游戏内复杂的艺术字（如开始行动按钮），设计了优雅的 OCR 盲点拦截与物理坐标兜底机制。

## 🏗️ 架构设计 (Architecture)

项目采用严格的工业级三层解耦架构：
1. **Layer 3: Agent Planner (大脑)**：`brain/agent_planner.py` + `prompt_templates.py` 负责视觉感知、指令拆解与动作调度。
2. **Layer 2: Skill Library (肌肉)**：`skills/skill_universal_click.py` 接收动态参数，执行标准化的技能动作。
3. **Layer 1: Vision Core (手眼)**：`core/vision_core.py` 负责隔离 ADB 物理连接与毫米级 OCR 坐标推算。

## 🛠️ 快速开始 (Quick Start)

### 1. 环境依赖
```bash
pip install airtest rapidocr_onnxruntime dashscope python-dotenv
```

### 2. 配置密钥
在项目根目录新建 .env 文件，填入你的通义千问 API Key：
```bash
DASHSCOPE_API_KEY=你的密钥
```

### 3. 启动主脑
   确保安卓模拟器已开启并在运行《明日方舟》，然后在终端运行：
```bash
python brain/agent_planner.py
```

