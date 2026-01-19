# test_apis.py
import os
from http import HTTPStatus

import anthropic
import dashscope


def require_env(name: str) -> str:
    """Read required env var or raise a clear error."""
    val = os.getenv(name)
    if not val:
        raise RuntimeError(
            f"环境变量 {name} 未设置。\n"
            f"macOS(Zsh) 可执行：\n"
            f"  echo \"export {name}='YOUR_KEY'\" >> ~/.zshrc\n"
            f"  source ~/.zshrc\n"
            f"然后重新运行脚本。"
        )
    return val


def test_claude() -> None:
    api_key = require_env("ANTHROPIC_API_KEY")

    client = anthropic.Anthropic(api_key=api_key)

    try:
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=256,
            messages=[{"role": "user", "content": "你好，请简单介绍一下你自己"}],
        )
        text = message.content[0].text if message.content else ""
        print("[Claude] 测试成功")
        print(text)
    except Exception as e:
        print("[Claude] 测试失败")
        print(f"错误信息: {e}")


def test_qwen() -> None:
    dashscope.api_key = require_env("DASHSCOPE_API_KEY")

    try:
        response = dashscope.Generation.call(
            model="qwen-plus",
            messages=[{"role": "user", "content": "你好，请简单介绍一下你自己"}],
            result_format="message",
        )

        if response.status_code == HTTPStatus.OK:
            content = response.output.choices[0].message.content
            print("[Qwen] 测试成功")
            print(content)
        else:
            print("[Qwen] 测试失败")
            print(f"HTTPStatus: {response.status_code}")
            print(f"错误信息: {response.message}")
    except Exception as e:
        print("[Qwen] 测试失败")
        print(f"错误信息: {e}")


if __name__ == "__main__":
    print("=== 测试 Claude ===")
    test_claude()
    print("\n=== 测试 通义千问 ===")
    test_qwen()

