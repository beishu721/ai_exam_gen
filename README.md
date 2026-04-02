# AI 试题生成机

基于 AI 的智能试题生成与练习系统，支持上传学习资料自动生成选择题和填空题。

## 功能特性

- **知识库管理**：上传 PDF、Word、TXT 格式的学习资料，自动解析存储
- **智能出题**：AI 自动根据资料内容生成单选题和填空题，包含知识点标签和详细解析
- **练习模式**：在线答题练习，自动批改并记录薄弱知识点
- **灵活配置**：支持自定义 API 地址，兼容 OpenAI、Azure 及各类第三方 API

## 技术栈

- **GUI 框架**：CustomTkinter（现代化 Tkinter 界面）
- **AI 接口**：OpenAI API（兼容各类第三方服务）
- **数据库**：SQLite
- **文件解析**：pypdf、python-docx

## 安装

### 环境要求

- Python 3.8+
- Windows / macOS / Linux

### 安装依赖

```bash
# 克隆项目
git clone https://github.com/your-username/ai_exam_gen.git
cd ai_exam_gen

# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# 安装依赖
pip install customtkinter openai pypdf python-docx
```

## 使用方法

### 启动程序

```bash
python main.py
```

或双击 `start.bat`（Windows）

### 配置 API

1. 启动程序后，点击左侧「设置」按钮
2. 填写 API Key 和 Base URL
3. 选择模型（默认 gpt-3.5-turbo）

### 生成试题

1. 点击「知识库管理」，上传学习资料（支持 PDF/Word/TXT）
2. 点击「试题生成」，选择资料和题目数量
3. 点击生成，等待 AI 生成试题

### 练习答题

1. 点击「练习/考试」
2. 选择题目开始练习
3. 系统自动批改并记录薄弱知识点

## 项目结构

```
ai_exam_gen/
├── main.py              # 程序入口
├── config.py            # 配置管理
├── config.json          # 配置文件
├── ai_engine.py         # AI 引擎（题目生成）
├── database.py          # 数据库操作
├── utils.py             # 工具函数（文件解析、JSON 验证）
├── start.bat            # Windows 启动脚本
├── data/
│   └── exam.db          # SQLite 数据库
└── gui/
    ├── main_window.py   # 主窗口
    ├── tab_knowledge.py # 知识库管理页
    ├── tab_generate.py  # 试题生成页
    ├── tab_practice.py  # 练习页
    └── tab_settings.py  # 设置页
```

## API 配置示例

### OpenAI 官方

```json
{
  "api_key": "sk-xxx",
  "base_url": "https://api.openai.com/v1",
  "model": "gpt-3.5-turbo"
}
```

### Azure OpenAI

```json
{
  "api_key": "your-azure-key",
  "base_url": "https://your-resource.openai.azure.com/openai/deployments/your-deployment",
  "model": "gpt-35-turbo"
}
```

### 国内第三方 API

```json
{
  "api_key": "your-api-key",
  "base_url": "https://api.example.com/v1",
  "model": "gpt-3.5-turbo"
}
```

## 题目格式

AI 生成的题目遵循以下 JSON 格式：

```json
[
  {
    "type": "single_choice",
    "knowledge_tag": "知识点标签",
    "question": "题干内容",
    "options": {
      "A": "选项A",
      "B": "选项B",
      "C": "选项C",
      "D": "选项D"
    },
    "answer": "A",
    "explanation": "答案解析"
  },
  {
    "type": "fill_blank",
    "knowledge_tag": "知识点标签",
    "question": "题干内容（下划线表示空）",
    "answer": "答案",
    "explanation": "答案解析"
  }
]
```

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！
