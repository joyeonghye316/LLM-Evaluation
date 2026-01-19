import pandas as pd
import matplotlib.pyplot as plt

# 设置中文显示
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS']  # Mac
plt.rcParams['axes.unicode_minus'] = False

# 读取评测数据
df = pd.read_excel('evaluation_sheet.xlsx')

print("=== 中韩双语LLM评测项目 - 数据分析报告 ===\n")

# 1. 整体表现对比
print("1. 各模型各维度平均分：")
model_scores = df.groupby('模型')[['准确性', '完整性', '指令遵循', '幻觉']].mean()
print(model_scores.round(2))
print()

# 2. 各语言表现
print("2. 各语言各维度平均分：")
lang_scores = df.groupby('语言')[['准确性', '完整性', '指令遵循', '幻觉']].mean()
print(lang_scores.round(2))
print()

# 3. 各任务类型表现
print("3. 各任务类型平均分：")
task_scores = df.groupby('类型')[['准确性', '完整性', '指令遵循', '幻觉']].mean()
print(task_scores.round(2))
print()

# 4. 模型在不同语言的表现
print("4. 各模型在不同语言的表现：")
model_lang = df.groupby(['模型', '语言'])[['准确性', '完整性', '指令遵循', '幻觉']].mean()
print(model_lang.round(2))
print()

# 5. 错误类型分布
print("5. 错误类型分布：")
error_counts = {}
for errors in df['错误类型'].dropna():
    if errors != '无':
        for error in str(errors).split(','):
            error = error.strip()
            if error:
                error_counts[error] = error_counts.get(error, 0) + 1
print(error_counts)
print()

# 6. 偏好统计
print("6. 用户偏好统计：")
claude_pref = ((df['模型'] == 'Claude') & (df['偏好'] == 1)).sum()
qwen_pref = ((df['模型'] == 'Qwen') & (df['偏好'] == 1)).sum()
print(f"Claude更优: {claude_pref}次 ({claude_pref / 20 * 100:.0f}%)")
print(f"Qwen更优: {qwen_pref}次 ({qwen_pref / 20 * 100:.0f}%)")
print(f"持平: {20 - claude_pref - qwen_pref}次")
print()

# 保存统计结果到文本文件
with open('analysis_summary.txt', 'w', encoding='utf-8') as f:
    f.write("=== 中韩双语LLM评测项目 - 数据分析摘要 ===\n\n")

    f.write("1. 各模型平均分：\n")
    f.write(model_scores.round(2).to_string())
    f.write("\n\n")

    f.write("2. 各语言平均分：\n")
    f.write(lang_scores.round(2).to_string())
    f.write("\n\n")

    f.write("3. 各任务类型平均分：\n")
    f.write(task_scores.round(2).to_string())
    f.write("\n\n")

    f.write("4. 错误类型分布：\n")
    f.write(str(error_counts))
    f.write("\n\n")

    f.write("5. 用户偏好：\n")
    f.write(f"Claude更优: {claude_pref}次 ({claude_pref / 20 * 100:.0f}%)\n")
    f.write(f"Qwen更优: {qwen_pref}次 ({qwen_pref / 20 * 100:.0f}%)\n")
    f.write(f"持平: {20 - claude_pref - qwen_pref}次\n")

print("✓ 分析摘要已保存到 analysis_summary.txt")
print("\n下一步：打开Excel制作简单图表")

