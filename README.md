<div align="center">

# 🎯 TaskPilot

**Intelligent AI Task Decomposition & Execution Engine CLI**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Cross--Platform-lightgrey.svg)]()
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero-brightgreen.svg)]()

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

</div>

---

<a name="english"></a>
## 🇺🇸 English

### 🎉 Introduction

**TaskPilot** is an intelligent CLI tool designed to help developers and project managers break down complex tasks into manageable subtasks, track progress, and boost productivity through AI-powered task decomposition.

**Key Differentiators:**
- 🧠 **Smart Task Decomposition** - Automatically breaks down tasks based on keywords and templates
- 📊 **Progress Tracking** - Visual progress bars and completion statistics
- 🎯 **Zero Dependencies** - Pure Python standard library, no external packages required
- ⚡ **Lightweight & Fast** - Minimal resource footprint, instant response
- 🔒 **Privacy First** - All data stored locally, no cloud services

### ✨ Core Features

| Feature | Description | Status |
|---------|-------------|--------|
| 📝 **Task Management** | Create, update, delete tasks with rich metadata | ✅ |
| 🧩 **Smart Decomposition** | AI-powered task breakdown into subtasks | ✅ |
| 📈 **Progress Tracking** | Visual progress bars and completion rates | ✅ |
| 🏷️ **Categorization** | Organize tasks by category, priority, and tags | ✅ |
| 📊 **Statistics** | Comprehensive task analytics and insights | ✅ |
| 🔍 **Filtering** | Filter tasks by status, category, priority | ✅ |
| 💾 **Local Storage** | JSON-based persistent storage | ✅ |

### 🚀 Quick Start

#### Installation

```bash
# Clone the repository
git clone https://github.com/gitstq/taskpilot.git
cd taskpilot

# Install globally
pip install .

# Or run directly
python taskpilot.py --help
```

#### Basic Usage

```bash
# Create a new task
taskpilot create "Develop new feature" -d "Implement user authentication module" -p high

# Create with auto-decomposition
taskpilot create "Build a web application" --smart

# List all tasks
taskpilot list

# Show task details
taskpilot show <task_id>

# Update subtask status
taskpilot update <task_id> <subtask_id> completed

# View statistics
taskpilot stats
```

### 📖 Detailed Usage

#### Creating Tasks

```bash
# Basic task creation
taskpilot create "Task Title"

# With description and priority
taskpilot create "Task Title" -d "Description" -p high

# With category and deadline
taskpilot create "Task Title" -c development --deadline 2025-12-31

# With tags
taskpilot create "Task Title" -t bug urgent frontend
```

#### Smart Decomposition

TaskPilot can automatically decompose tasks based on keywords:

```bash
# Development tasks
taskpilot create "Build a mobile app" --smart
# Generates: Requirements Analysis → Environment Setup → Core Development → Testing → Documentation

# Writing tasks
taskpilot create "Write technical blog post" --smart
# Generates: Research → Outline → Draft → Review → Polish

# Research tasks
taskpilot create "Market research analysis" --smart
# Generates: Literature Review → Data Collection → Analysis → Conclusions → Report
```

#### Managing Subtasks

```bash
# View task with subtasks
taskpilot show <task_id>

# Update subtask status
taskpilot update <task_id> <subtask_id> in_progress
taskpilot update <task_id> <subtask_id> completed -n "Finished implementation"

# Available statuses: pending, in_progress, completed, blocked
```

#### Filtering Tasks

```bash
# Filter by status
taskpilot list --status pending
taskpilot list --status completed

# Filter by category
taskpilot list --category development

# Filter by priority
taskpilot list --priority high
```

### 💡 Design Philosophy

TaskPilot was designed with these principles:

1. **Simplicity First** - No complex setup or learning curve
2. **Developer-Friendly** - CLI-first approach for terminal users
3. **Extensible** - Easy to add new task templates and features
4. **Portable** - Single Python file, runs anywhere Python is available

### 📦 Building & Distribution

```bash
# Build standalone executable
pip install pyinstaller
pyinstaller --onefile --name taskpilot taskpilot.py

# The executable will be in dist/taskpilot
```

### 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<a name="简体中文"></a>
## 🇨🇳 简体中文

### 🎉 项目介绍

**TaskPilot** 是一个智能CLI工具，旨在帮助开发者和项目经理将复杂任务分解为可管理的子任务，跟踪进度，并通过AI驱动的任务分解提高生产力。

**核心差异化亮点：**
- 🧠 **智能任务分解** - 基于关键词和模板自动分解任务
- 📊 **进度追踪** - 可视化进度条和完成统计
- 🎯 **零依赖** - 纯Python标准库，无需外部包
- ⚡ **轻量快速** - 最小资源占用，即时响应
- 🔒 **隐私优先** - 所有数据本地存储，无云服务

### ✨ 核心特性

| 特性 | 描述 | 状态 |
|------|------|------|
| 📝 **任务管理** | 创建、更新、删除带有丰富元数据的任务 | ✅ |
| 🧩 **智能分解** | AI驱动的任务分解为子任务 | ✅ |
| 📈 **进度追踪** | 可视化进度条和完成率 | ✅ |
| 🏷️ **分类管理** | 按类别、优先级和标签组织任务 | ✅ |
| 📊 **统计分析** | 全面的任务分析和洞察 | ✅ |
| 🔍 **筛选过滤** | 按状态、类别、优先级筛选任务 | ✅ |
| 💾 **本地存储** | 基于JSON的持久化存储 | ✅ |

### 🚀 快速开始

#### 安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/taskpilot.git
cd taskpilot

# 全局安装
pip install .

# 或直接运行
python taskpilot.py --help
```

#### 基本用法

```bash
# 创建新任务
taskpilot create "开发新功能" -d "实现用户认证模块" -p high

# 创建并自动分解任务
taskpilot create "构建Web应用" --smart

# 列出所有任务
taskpilot list

# 显示任务详情
taskpilot show <task_id>

# 更新子任务状态
taskpilot update <task_id> <subtask_id> completed

# 查看统计信息
taskpilot stats
```

### 📖 详细使用指南

#### 创建任务

```bash
# 基本任务创建
taskpilot create "任务标题"

# 带描述和优先级
taskpilot create "任务标题" -d "任务描述" -p high

# 带类别和截止日期
taskpilot create "任务标题" -c development --deadline 2025-12-31

# 带标签
taskpilot create "任务标题" -t bug urgent frontend
```

#### 智能分解

TaskPilot可以基于关键词自动分解任务：

```bash
# 开发任务
taskpilot create "构建移动应用" --smart
# 生成：需求分析 → 环境搭建 → 核心开发 → 测试 → 文档

# 写作任务
taskpilot create "撰写技术博客" --smart
# 生成：资料收集 → 大纲撰写 → 初稿 → 审核 → 润色

# 研究任务
taskpilot create "市场研究分析" --smart
# 生成：文献调研 → 数据收集 → 分析 → 结论 → 报告
```

#### 管理子任务

```bash
# 查看任务及子任务
taskpilot show <task_id>

# 更新子任务状态
taskpilot update <task_id> <subtask_id> in_progress
taskpilot update <task_id> <subtask_id> completed -n "完成实现"

# 可用状态：pending, in_progress, completed, blocked
```

#### 筛选任务

```bash
# 按状态筛选
taskpilot list --status pending
taskpilot list --status completed

# 按类别筛选
taskpilot list --category development

# 按优先级筛选
taskpilot list --priority high
```

### 💡 设计理念

TaskPilot遵循以下设计原则：

1. **简洁优先** - 无需复杂设置或学习曲线
2. **开发者友好** - 面向终端用户的CLI优先方法
3. **可扩展** - 易于添加新任务模板和功能
4. **可移植** - 单Python文件，可在任何有Python的地方运行

### 📦 构建与分发

```bash
# 构建独立可执行文件
pip install pyinstaller
pyinstaller --onefile --name taskpilot taskpilot.py

# 可执行文件将在 dist/taskpilot 中
```

### 🤝 贡献指南

我们欢迎贡献！请参阅 [CONTRIBUTING.md](CONTRIBUTING.md) 了解指南。

### 📄 开源协议

本项目采用 MIT 协议 - 详情请参阅 [LICENSE](LICENSE) 文件。

---

<a name="繁體中文"></a>
## 🇹

<a name="繁體中文"></a>
## 🇹
🇼 繁體中文

### 🎉 專案介紹

**TaskPilot** 是一個智能CLI工具，旨在幫助開發者和專案經理將複雜任務分解為可管理的子任務，追蹤進度，並通過AI驅動的任務分解提高生產力。

**核心差異化亮點：**
- 🧠 **智能任務分解** - 基於關鍵詞和模板自動分解任務
- 📊 **進度追蹤** - 可視化進度條和完成統計
- 🎯 **零依賴** - 純Python標準庫，無需外部套件
- ⚡ **輕量快速** - 最小資源佔用，即時響應
- 🔒 **隱私優先** - 所有數據本地存儲，無雲端服務

### ✨ 核心特性

| 特性 | 描述 | 狀態 |
|------|------|------|
| 📝 **任務管理** | 創建、更新、刪除帶有豐富元數據的任務 | ✅ |
| 🧩 **智能分解** | AI驅動的任務分解為子任務 | ✅ |
| 📈 **進度追蹤** | 可視化進度條和完成率 | ✅ |
| 🏷️ **分類管理** | 按類別、優先級和標籤組織任務 | ✅ |
| 📊 **統計分析** | 全面的任務分析和洞察 | ✅ |
| 🔍 **篩選過濾** | 按狀態、類別、優先級篩選任務 | ✅ |
| 💾 **本地存儲** | 基於JSON的持久化存儲 | ✅ |

### 🚀 快速開始

#### 安裝

```bash
# 克隆倉庫
git clone https://github.com/gitstq/taskpilot.git
cd taskpilot

# 全局安裝
pip install .

# 或直接運行
python taskpilot.py --help
```

#### 基本用法

```bash
# 創建新任務
taskpilot create "開發新功能" -d "實現用戶認證模組" -p high

# 創建並自動分解任務
taskpilot create "構建Web應用" --smart

# 列出所有任務
taskpilot list

# 顯示任務詳情
taskpilot show <task_id>

# 更新子任務狀態
taskpilot update <task_id> <subtask_id> completed

# 查看統計信息
taskpilot stats
```

### 📖 詳細使用指南

#### 創建任務

```bash
# 基本任務創建
taskpilot create "任務標題"

# 帶描述和優先級
taskpilot create "任務標題" -d "任務描述" -p high

# 帶類別和截止日期
taskpilot create "任務標題" -c development --deadline 2025-12-31

# 帶標籤
taskpilot create "任務標題" -t bug urgent frontend
```

#### 智能分解

TaskPilot可以基於關鍵詞自動分解任務：

```bash
# 開發任務
taskpilot create "構建行動應用" --smart
# 生成：需求分析 → 環境搭建 → 核心開發 → 測試 → 文件

# 寫作任務
taskpilot create "撰寫技術部落格" --smart
# 生成：資料收集 → 大綱撰寫 → 初稿 → 審核 → 潤色

# 研究任務
taskpilot create "市場研究分析" --smart
# 生成：文獻調研 → 數據收集 → 分析 → 結論 → 報告
```

#### 管理子任務

```bash
# 查看任務及子任務
taskpilot show <task_id>

# 更新子任務狀態
taskpilot update <task_id> <subtask_id> in_progress
taskpilot update <task_id> <subtask_id> completed -n "完成實現"

# 可用狀態：pending, in_progress, completed, blocked
```

#### 篩選任務

```bash
# 按狀態篩選
taskpilot list --status pending
taskpilot list --status completed

# 按類別篩選
taskpilot list --category development

# 按優先級篩選
taskpilot list --priority high
```

### 💡 設計理念

TaskPilot遵循以下設計原則：

1. **簡潔優先** - 無需複雜設置或學習曲線
2. **開發者友好** - 面向終端用戶的CLI優先方法
3. **可擴展** - 易於添加新任務模板和功能
4. **可移植** - 單Python文件，可在任何有Python的地方運行

### 📦 構建與分發

```bash
# 構建獨立可執行文件
pip install pyinstaller
pyinstaller --onefile --name taskpilot taskpilot.py

# 可執行文件將在 dist/taskpilot 中
```

### 🤝 貢獻指南

我們歡迎貢獻！請參閱 [CONTRIBUTING.md](CONTRIBUTING.md) 了解指南。

### 📄 開源協議

本專案採用 MIT 協議 - 詳情請參閱 [LICENSE](LICENSE) 文件。
