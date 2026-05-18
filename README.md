<div align="center">

# 🔄 ContentMorph

**轻量级多源内容智能转换引擎**

*Lightweight Multi-Source Content Intelligent Transformation Engine*

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-brightgreen.svg)]()
[![Ollama](https://img.shields.io/badge/Ollama-Compatible-orange.svg)]()

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

</div>

---

<a name="简体中文"></a>
## 🎉 简体中文

### 项目介绍

**ContentMorph** 是一个**零依赖**的轻量级内容转换引擎，能够将任意来源的内容（URL、文件、文本）智能转换为多种格式：摘要、思维导图、测验、技术文档、JSON结构化数据、博客文章等。

**灵感来源**：GitHub Trending 热门项目 [qiaomu-anything-to-notebooklm](https://github.com/joeseesun/qiaomu-anything-to-notebooklm)，但我们实现了**完全本地化**的解决方案，无需依赖外部 NotebookLM API。

### ✨ 核心特性

- 🚀 **零依赖** - 仅使用 Python 标准库，无需安装任何第三方包
- 🌐 **多源支持** - 支持 URL、本地文件、剪贴板、原始文本
- 📝 **多格式输出** - 摘要、思维导图、测验、技术文档、JSON、博客
- 🤖 **AI 增强** - 可选集成 Ollama 本地 LLM 进行智能转换
- 🔒 **隐私优先** - 所有处理本地完成，数据不会离开您的设备
- 🛡️ **智能抓取** - 多级回退策略，自动绕过常见反爬机制
- 📦 **开箱即用** - 单文件 CLI 工具，下载即可使用

### 🚀 快速开始

#### 环境要求

- Python 3.9+
- （可选）Ollama - 用于 AI 增强功能

#### 安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/ContentMorph.git
cd ContentMorph

# 一键安装
./install.sh

# 或使用 pip
pip install -e .
```

#### 基础用法

```bash
# 从 URL 生成摘要
contentmorph "https://example.com/article" --format summary

# 将文件转换为思维导图
contentmorph ./document.txt --format mindmap -o output.md

# 生成测验
contentmorph "https://example.com/tutorial" --format quiz

# 转换为 JSON 结构化数据
contentmorph ./data.txt --format json -o data.json

# 生成技术文档
contentmorph ./code.py --format documentation

# 转换为博客文章
contentmorph "https://news.example.com/story" --format blog
```

#### 支持的格式

| 格式 | 说明 | 示例触发词 |
|------|------|-----------|
| 📄 **summary** | 内容摘要 | "生成摘要" |
| 🗺️ **mindmap** | 思维导图 | "生成脑图" |
| 📝 **quiz** | 测验题目 | "生成测验" |
| 📚 **documentation** | 技术文档 | "生成文档" |
| 🔧 **json** | JSON 结构化数据 | "提取数据" |
| ✍️ **blog** | 博客文章 | "生成博客" |

### 📖 详细使用指南

#### 环境检查

```bash
# 检查系统环境
python3 check_env.py

# 检查 Ollama 状态
contentmorph --check
```

#### 从 URL 获取内容

```bash
# 基本用法
contentmorph "https://example.com/page"

# 指定输出格式和文件
contentmorph "https://example.com/article" -f mindmap -o article_mindmap.md
```

#### 处理本地文件

```bash
# 支持格式：.txt, .md, .json, .py, .js, .html, .yaml 等
contentmorph ./README.md --format summary
contentmorph ./script.py --format documentation
contentmorph ./data.json --format blog
```

#### AI 增强模式（推荐）

安装并配置 Ollama 以获得最佳效果：

```bash
# 安装 Ollama
# macOS/Linux: curl -fsSL https://ollama.com/install.sh | sh

# 拉取模型
ollama pull glm-4.1

# 启动 Ollama 服务
ollama serve

# 在另一个终端使用 ContentMorph
contentmorph "https://example.com" --format summary
```

### 💡 设计思路

#### 技术选型原因

1. **纯标准库实现** - 消除依赖地狱，确保在任何 Python 环境都能运行
2. **urllib 而非 requests** - 减少外部依赖，同时满足基本 HTTP 需求
3. **Ollama 集成** - 支持本地 LLM，保护数据隐私
4. **多级回退策略** - 提高 URL 抓取成功率

#### 架构设计

```
用户输入 → 内容获取 → 格式转换 → 输出
    ↓           ↓           ↓
  URL/      HTML解析/    AI/_fallback
  文件/     文本提取     格式转换
  文本
```

### 📦 打包与部署

#### 作为 Python 包安装

```bash
pip install -e .
```

#### 独立脚本使用

```bash
# 直接运行
python3 main.py "https://example.com" --format summary

# 或设置为可执行
chmod +x main.py
./main.py --help
```

### 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: Add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建 Pull Request

### 📄 开源协议

[MIT License](LICENSE) - 详见 LICENSE 文件

---

<a name="繁體中文"></a>
## 🎉 繁體中文

### 專案介紹

**ContentMorph** 是一個**零依賴**的輕量級內容轉換引擎，能夠將任意來源的內容（URL、檔案、文字）智慧轉換為多種格式：摘要、心智圖、測驗、技術文件、JSON 結構化資料、部落格文章等。

### ✨ 核心特性

- 🚀 **零依賴** - 僅使用 Python 標準庫，無需安裝任何第三方套件
- 🌐 **多源支援** - 支援 URL、本地檔案、剪貼簿、原始文字
- 📝 **多格式輸出** - 摘要、心智圖、測驗、技術文件、JSON、部落格
- 🤖 **AI 增強** - 可選整合 Ollama 本地 LLM 進行智慧轉換
- 🔒 **隱私優先** - 所有處理本地完成，資料不會離開您的裝置
- 🛡️ **智慧抓取** - 多級回退策略，自動繞過常見反爬機制
- 📦 **開箱即用** - 單檔案 CLI 工具，下載即可使用

### 🚀 快速開始

#### 環境要求

- Python 3.9+
- （可選）Ollama - 用於 AI 增強功能

#### 安裝

```bash
# 克隆倉庫
git clone https://github.com/gitstq/ContentMorph.git
cd ContentMorph

# 一鍵安裝
./install.sh
```

#### 基礎用法

```bash
# 從 URL 生成摘要
contentmorph "https://example.com/article" --format summary

# 將檔案轉換為心智圖
contentmorph ./document.txt --format mindmap -o output.md

# 生成測驗
contentmorph "https://example.com/tutorial" --format quiz
```

### 📄 開源協議

[MIT License](LICENSE)

---

<a name="english"></a>
## 🎉 English

### Introduction

**ContentMorph** is a **zero-dependency** lightweight content transformation engine that intelligently converts content from any source (URL, file, text) into multiple formats: summaries, mind maps, quizzes, technical documentation, JSON structured data, blog posts, and more.

**Inspiration**: GitHub Trending project [qiaomu-anything-to-notebooklm](https://github.com/joeseesun/qiaomu-anything-to-notebooklm), but we implemented a **fully local** solution without relying on external NotebookLM API.

### ✨ Key Features

- 🚀 **Zero Dependencies** - Uses only Python standard library, no third-party packages needed
- 🌐 **Multi-Source Support** - Supports URLs, local files, clipboard, raw text
- 📝 **Multiple Output Formats** - Summary, mind map, quiz, documentation, JSON, blog
- 🤖 **AI Enhanced** - Optional Ollama local LLM integration for intelligent transformation
- 🔒 **Privacy First** - All processing done locally, data never leaves your device
- 🛡️ **Smart Fetching** - Multi-level fallback strategies to bypass common anti-scraping
- 📦 **Ready to Use** - Single-file CLI tool, works out of the box

### 🚀 Quick Start

#### Requirements

- Python 3.9+
- (Optional) Ollama - for AI-enhanced features

#### Installation

```bash
# Clone repository
git clone https://github.com/gitstq/ContentMorph.git
cd ContentMorph

# One-click install
./install.sh

# Or use pip
pip install -e .
```

#### Basic Usage

```bash
# Generate summary from URL
contentmorph "https://example.com/article" --format summary

# Convert file to mind map
contentmorph ./document.txt --format mindmap -o output.md

# Generate quiz
contentmorph "https://example.com/tutorial" --format quiz

# Convert to JSON structured data
contentmorph ./data.txt --format json -o data.json

# Generate technical documentation
contentmorph ./code.py --format documentation

# Convert to blog post
contentmorph "https://news.example.com/story" --format blog
```

#### Supported Formats

| Format | Description | Example Trigger |
|--------|-------------|-----------------|
| 📄 **summary** | Content summary | "generate summary" |
| 🗺️ **mindmap** | Mind map | "create mind map" |
| 📝 **quiz** | Quiz questions | "generate quiz" |
| 📚 **documentation** | Technical documentation | "generate docs" |
| 🔧 **json** | JSON structured data | "extract data" |
| ✍️ **blog** | Blog post | "generate blog" |

### 📖 Detailed Usage Guide

#### Environment Check

```bash
# Check system environment
python3 check_env.py

# Check Ollama status
contentmorph --check
```

#### Fetch Content from URL

```bash
# Basic usage
contentmorph "https://example.com/page"

# Specify output format and file
contentmorph "https://example.com/article" -f mindmap -o article_mindmap.md
```

#### Process Local Files

```bash
# Supported formats: .txt, .md, .json, .py, .js, .html, .yaml, etc.
contentmorph ./README.md --format summary
contentmorph ./script.py --format documentation
contentmorph ./data.json --format blog
```

#### AI Enhanced Mode (Recommended)

Install and configure Ollama for best results:

```bash
# Install Ollama
# macOS/Linux: curl -fsSL https://ollama.com/install.sh | sh

# Pull model
ollama pull glm-4.1

# Start Ollama server
ollama serve

# Use ContentMorph in another terminal
contentmorph "https://example.com" --format summary
```

### 💡 Design Philosophy

#### Technical Choices

1. **Pure Standard Library** - Eliminate dependency hell, ensure it runs in any Python environment
2. **urllib instead of requests** - Reduce external dependencies while meeting basic HTTP needs
3. **Ollama Integration** - Support local LLM, protect data privacy
4. **Multi-level Fallback** - Improve URL fetching success rate

#### Architecture

```
User Input → Content Fetch → Format Transform → Output
    ↓              ↓                ↓
  URL/        HTML Parse/      AI/fallback
  File/       Text Extract     Transform
  Text
```

### 📦 Packaging & Deployment

#### Install as Python Package

```bash
pip install -e .
```

#### Use as Standalone Script

```bash
# Run directly
python3 main.py "https://example.com" --format summary

# Or make executable
chmod +x main.py
./main.py --help
```

### 🤝 Contributing

Contributions are welcome! Please feel free to submit issues and pull requests.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'feat: Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Create a Pull Request

### 📄 License

[MIT License](LICENSE) - see LICENSE file for details

---

<div align="center">

**Made with ❤️ by [gitstq](https://github.com/gitstq)**

If you find this project helpful, please give it a ⭐ Star!

</div>
