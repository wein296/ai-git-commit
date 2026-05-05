"""
AI Git Commit Message Generator
使用 AI 自动生成规范的 Git 提交信息
"""

import os
import sys
import subprocess
import json
import argparse
from pathlib import Path

try:
    import requests
except ImportError:
    print("请先安装依赖: pip install -r requirements.txt")
    sys.exit(1)


class AIGitCommit:
    def __init__(self, api_key: str = None, model: str = "gpt-3.5-turbo", provider: str = "openai"):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.model = model
        self.provider = provider
        self.api_url = self._get_api_url()

    def _get_api_url(self) -> str:
        if self.provider == "openai":
            return "https://api.openai.com/v1/chat/completions"
        elif self.provider == "deepseek":
            return "https://api.deepseek.com/chat/completions"
        else:
            return "https://api.openai.com/v1/chat/completions"

    def get_git_diff(self) -> str:
        """获取当前 git 变更内容"""
        try:
            result = subprocess.run(
                ["git", "diff", "--cached"],
                capture_output=True,
                text=True,
                check=True
            )
            if not result.stdout.strip():
                result = subprocess.run(
                    ["git", "diff"],
                    capture_output=True,
                    text=True,
                    check=True
                )
            return result.stdout
        except subprocess.CalledProcessError as e:
            print(f"错误: 无法获取 git diff - {e}")
            sys.exit(1)
        except FileNotFoundError:
            print("错误: 未找到 git 命令，请确保已安装 git")
            sys.exit(1)

    def get_git_status(self) -> str:
        """获取 git 状态摘要"""
        try:
            result = subprocess.run(
                ["git", "status", "--short"],
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout
        except subprocess.CalledProcessError:
            return ""

    def generate_commit_message(self, diff: str, status: str = "") -> str:
        """调用 AI 生成 commit message"""
        if not self.api_key:
            raise ValueError("未设置 API Key，请设置 OPENAI_API_KEY 环境变量或使用 --key 参数")

        prompt = f"""你是一个专业的 Git Commit Message 生成助手。
请根据以下 Git 变更内容，生成一个简洁、规范的提交信息。

要求：
1. 使用中文描述（代码术语保持英文）
2. 遵循 Conventional Commits 规范：type(scope): description
3. type 可以是：feat/fix/docs/style/refactor/test/chore/build/ci/perf/revert
4. 第一行不超过 50 个字符
5. 如有必要，空一行后添加详细说明
6. 只输出 commit message，不要其他内容

Git 状态概要：
{status}

Git 变更详情：
{diff[:4000]}"""

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        data = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": "你是一个专业的 Git Commit Message 生成助手，擅长生成规范、清晰的提交信息。"},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.3,
            "max_tokens": 200
        }

        try:
            response = requests.post(self.api_url, headers=headers, json=data, timeout=30)
            response.raise_for_status()
            result = response.json()
            return result["choices"][0]["message"]["content"].strip()
        except requests.exceptions.RequestException as e:
            print(f"API 调用失败: {e}")
            sys.exit(1)

    def execute_commit(self, message: str):
        """执行 git commit"""
        try:
            subprocess.run(["git", "commit", "-m", message], check=True)
            print("✅ 提交成功！")
        except subprocess.CalledProcessError as e:
            print(f"提交失败: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="🤖 AI Git Commit Message Generator - 使用 AI 自动生成规范的 Git 提交信息",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  ai-commit                    # 生成 commit message 并询问是否提交
  ai-commit --commit           # 直接生成并自动提交
  ai-commit --provider deepseek # 使用 DeepSeek API
  ai-commit --key YOUR_KEY     # 指定 API Key
        """
    )

    parser.add_argument(
        "--commit", "-c",
        action="store_true",
        help="生成后直接执行 commit（不询问）"
    )
    parser.add_argument(
        "--key", "-k",
        type=str,
        help="指定 API Key"
    )
    parser.add_argument(
        "--model", "-m",
        type=str,
        default="gpt-3.5-turbo",
        help="指定 AI 模型（默认: gpt-3.5-turbo）"
    )
    parser.add_argument(
        "--provider", "-p",
        type=str,
        choices=["openai", "deepseek"],
        default="openai",
        help="选择 API 提供商（默认: openai）"
    )
    parser.add_argument(
        "--print-only",
        action="store_true",
        help="只打印生成的消息，不执行任何 git 操作"
    )

    args = parser.parse_args()

    agent = AIGitCommit(
        api_key=args.key,
        model=args.model,
        provider=args.provider
    )

    print("🔍 正在分析代码变更...")

    diff = agent.get_git_diff()
    status = agent.get_git_status()

    if not diff.strip():
        print("⚠️  没有检测到代码变更")
        return

    print("🤖 正在生成 commit message...")
    message = agent.generate_commit_message(diff, status)

    print("\n" + "=" * 50)
    print("📝 生成的 Commit Message:")
    print("=" * 50)
    print(message)
    print("=" * 50 + "\n")

    if args.print_only:
        return

    if args.commit:
        confirm = "y"
    else:
        confirm = input("是否使用此消息提交？(y/n): ").strip().lower()

    if confirm == "y":
        agent.execute_commit(message)
    else:
        print("❌ 已取消提交")


if __name__ == "__main__":
    main()
