import os
from http import HTTPStatus
import anthropic
import dashscope
import pandas as pd
import time

# 读取环境变量
CLAUDE_API_KEY = os.getenv("ANTHROPIC_API_KEY")
QWEN_API_KEY = os.getenv("DASHSCOPE_API_KEY")

# 初始化
claude_client = anthropic.Anthropic(api_key=CLAUDE_API_KEY)
dashscope.api_key = QWEN_API_KEY


def call_claude(prompt):
    """调用Claude API"""
    try:
        message = claude_client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}]
        )
        return message.content[0].text
    except Exception as e:
        return f"Error: {str(e)}"


def call_qwen(prompt):
    """调用通义千问API"""
    try:
        response = dashscope.Generation.call(
            model='qwen-plus',
            messages=[{'role': 'user', 'content': prompt}],
            result_format='message'
        )
        if response.status_code == HTTPStatus.OK:
            return response.output.choices[0].message.content
        else:
            return f"Error: {response.message}"
    except Exception as e:
        return f"Error: {str(e)}"


def main():
    # 读取任务
    df = pd.read_csv('test_tasks.csv')

    results = []

    for idx, row in df.iterrows():
        print(f"\n处理任务 {row['ID']}/{len(df)}: {row['Prompt'][:30]}...")

        # 调用Claude
        print("  调用Claude...")
        claude_output = call_claude(row['Prompt'])
        time.sleep(1)  # 避免限流

        # 调用通义千问
        print("  调用通义千问...")
        qwen_output = call_qwen(row['Prompt'])
        time.sleep(1)

        results.append({
            'ID': row['ID'],
            '类型': row['类型'],
            '语言': row['语言'],
            'Prompt': row['Prompt'],
            'Claude输出': claude_output,
            'Qwen输出': qwen_output
        })

        print(f"  ✓ 完成")

    # 保存结果
    output_df = pd.DataFrame(results)
    output_df.to_csv('model_outputs.csv', index=False, encoding='utf-8-sig')
    output_df.to_excel('model_outputs.xlsx', index=False)

    print("\n=== 全部完成！===")
    print(f"结果已保存到 model_outputs.xlsx")


if __name__ == "__main__":
    main()
