# AI Git Commit Message Generator 🤖

> 使用 AI 自动生成规范的 Git 提交信息，让每次提交都清晰专业！

## ✨ 功能特点

- 🔍 **智能分析** - 自动扫描你的代码变更内容
- 🤖 **AI 生成** - 调用 AI 生成规范的 commit message
- 📝 **规范格式** - 遵循 Conventional Commits 规范
- ⚡ **简单易用** - 一行命令即可使用
- 🔌 **多模型支持** - 支持 OpenAI / DeepSeek 等 API

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 设置 API Key

**方式一：环境变量（推荐）**
```bash
# Windows
set OPENAI_API_KEY=your-api-key-here

# Linux/Mac
export OPENAI_API_KEY=your-api-key-here
```

**方式二：命令行参数**
```bash
ai-commit --key your-api-key-here
```

### 3. 使用工具

```bash
# 基本用法：生成 commit message 并询问是否提交
python ai_commit.py

# 直接提交（不询问）
python ai_commit.py --commit

# 使用 DeepSeek API
python ai_commit.py --provider deepseek

# 只打印消息，不执行 git 操作
python ai_commit.py --print-only
```

## 📖 使用示例

### 场景 1：日常开发

```bash
# 1. 你修改了一些代码文件
git add .

# 2. 运行 AI 生成器
python ai_commit.py

# 3. 查看生成的消息，确认后自动提交
```

### 场景 2：批量处理

```bash
# 在脚本中使用
python ai_commit.py --commit --model gpt-4
```

## 🔧 支持的参数

| 参数 | 简写 | 说明 |
|------|------|------|
| `--commit` | `-c` | 生成后直接执行 commit |
| `--key` | `-k` | 指定 API Key |
| `--model` | `-m` | 指定 AI 模型（默认: gpt-3.5-turbo） |
| `--provider` | `-p` | 选择 API 提供商（openai/deepseek） |
| `--print-only` | | 只打印生成的消息 |

## 📋 生成的 Commit Message 示例

```
feat(auth): add JWT token refresh mechanism

- Implement automatic token refresh before expiration
- Add refresh token storage in http-only cookie
- Handle token refresh failure with proper error message
```

## 🎯 适用场景

- ✅ 日常开发的快速提交
- ✅ 团队协作时保持 commit message 规范
- ✅ legacy 项目补充规范化提交信息
- ✅ 学习如何写好 commit message

## ⚙️ 技术架构

```
Git Repository → 获取 Diff → AI 分析 → 生成 Message → 可选: 自动提交
```

## 🌟 核心逻辑流

1. **变更检测**: 使用 `git diff` 获取暂存区或工作区的代码变更
2. **智能分析**: 将变更内容发送给 AI API 进行语义分析
3. **规范生成**: AI 根据 Conventional Commits 规范生成结构化提交信息
4. **用户确认**: 展示生成的消息，由用户决定是否使用
5. **自动提交**: 可选地直接执行 `git commit`

## 📊 支持的 Commit 类型

| Type | 说明 |
|------|------|
| `feat` | 新功能 |
| `fix` | Bug 修复 |
| `docs` | 文档更新 |
| `style` | 代码格式调整 |
| `refactor` | 代码重构 |
| `test` | 测试相关 |
| `chore` | 构建/工具变动 |
| `build` | 构建系统变更 |
| `ci` | CI/CD 配置 |
| `perf` | 性能优化 |
| `revert` | 回滚提交 |

## 🔒 安全说明

- API Key 仅在本地使用，不会上传或存储
- 代码变更内容仅发送至你选择的 AI API 服务商
- 建议使用环境变量管理敏感信息

## 📄 License

MIT License - 详见 [LICENSE](LICENSE) 文件

## 🙏 致谢

- [OpenAI](https://openai.com/) - 提供 GPT API
- [DeepSeek](https://deepseek.com/) - 提供开源替代方案
- [Conventional Commits](https://www.conventionalcommits.org/) - 提交规范标准

---

⭐ 如果这个工具有帮助，欢迎给个 Star！
