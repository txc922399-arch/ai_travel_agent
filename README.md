# 🌍 AI Travel Agent｜AI智能旅行规划助手

## 🇨🇳 中文版

### 📌 项目简介

AI Travel Agent 是一个基于大语言模型（LLM）构建的智能旅行规划助手。
用户只需输入旅行目的地与基本需求（如天数、预算、偏好），系统即可自动生成结构化、可执行的旅行攻略。

该项目结合了 **大模型API调用 + Prompt工程 + Streamlit前端界面**，实现了一个轻量级但完整的 AI Agent 应用原型。

---

### 🚀 核心功能

* 🧭 智能生成旅行攻略（按天规划行程）
* 🏨 推荐住宿与交通方案
* 🍜 推荐本地美食与景点
* 💰 自动预算拆解（交通 / 住宿 / 餐饮）
* 📄 输出结构化旅行方案（适合直接使用）
* 🌐 Web界面交互（Streamlit）

---

### 🧠 技术架构

* 大模型接口：LLM API（doubao-seed-2-0-pro-260215）
* Prompt工程：结构化提示词设计（角色 + 任务 + 输出格式约束）
* 前端框架：Streamlit
* 后端逻辑：Python
* 数据处理：字符串解析 + 简单结构化输出

---

### 🗂️ 项目结构

```bash
ai_travel_agent/
│
├── app.py              # Streamlit 前端入口
├── txc_agent.py           # AI调用与Prompt封装
├── requirements.txt   # 依赖环境
├── README.md
```

---

### ⚙️ 快速开始

#### 1️⃣ 克隆项目

```bash
git clone https://github.com/your-username/ai_travel_agent.git
cd ai_travel_agent
```

---

#### 2️⃣ 创建虚拟环境

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

#### 3️⃣ 安装依赖

```bash
pip install -r requirements.txt
```

---

#### 4️⃣ 配置 API Key

在项目根目录创建 `.env` 文件：

```bash
API_KEY=你的大模型API_KEY
```

---

#### 5️⃣ 运行项目

```bash
streamlit run app.py
```

---

### 🧩 项目亮点

* 🎯 **Prompt工程能力**：通过角色设定 + 输出格式约束，实现稳定结构化输出
* 🤖 **AI Agent雏形设计**：将“旅行规划任务”拆解为可执行模块
* 🧱 **工程化思维**：实现 API + 前端 UI + 逻辑分层
* 📊 **可复现性强**：使用 requirements.txt 一键运行
* 💡 **产品化思维**：面向真实用户场景（旅行规划痛点）

---

### 🔮 可优化方向

* 接入地图 API（路线可视化）
* 增加多轮对话（真正 AI Agent）
* 接入数据库保存历史行程
* 增加用户画像（个性化推荐）
* 支持多模型切换（DeepSeek / GPT / 星火）

---

### 👨‍💻 作者

* Name: XC T
* Focus: AI产品 / 数据分析 / 信息管理
* Project Type: AI应用原型 / 作品集项目

---

---

# 🇺🇸 English Version

# 🌍 AI Travel Agent｜AI Smart Travel Planning Assistant

---

## 📌 Project Overview

AI Travel Agent is an intelligent travel planning assistant powered by Large Language Models (LLMs).

Users simply input a destination and basic requirements (such as duration, budget, and preferences), and the system automatically generates a structured and actionable travel itinerary.

This project combines **LLM API integration + Prompt Engineering + Streamlit frontend**, forming a lightweight but complete AI Agent prototype.

---

## 🚀 Key Features

- 🧭 Automatically generates day-by-day travel itineraries  
- 🏨 Hotel and transportation recommendations  
- 🍜 Local food and attraction suggestions  
- 💰 Automatic budget breakdown (transport / accommodation / dining)  
- 📄 Structured travel plan output (ready to use)  
- 🌐 Interactive web UI built with Streamlit  

---

## 🧠 Tech Stack

- LLM API: Doubao-Seed-2.0-Pro-260215  
- Prompt Engineering: Role-based prompting with structured output constraints  
- Frontend: Streamlit  
- Backend: Python  
- Data Processing: String parsing + structured text generation  

---

## 🗂️ Project Structure

```bash
ai_travel_agent/
│
├── app.py              # Streamlit frontend entry
├── txc_agent.py        # AI calling & prompt wrapper
├── requirements.txt    # Dependencies
├── README.md