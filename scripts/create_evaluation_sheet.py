import pandas as pd

# 读取模型输出
df = pd.read_excel('model_outputs.xlsx')

# 创建评测表格（将每个任务拆分成两行：Claude一行，Qwen一行）
evaluation_data = []

for idx, row in df.iterrows():
    # Claude的评测行
    evaluation_data.append({
        'ID': row['ID'],
        '类型': row['类型'],
        '语言': row['语言'],
        'Prompt': row['Prompt'],
        '模型': 'Claude',
        '模型输出': row['Claude输出'],
        '准确性': '',
        '完整性': '',
        '指令遵循': '',
        '幻觉': '',
        '错误类型': '',
        '备注': ''
    })

    # Qwen的评测行
    evaluation_data.append({
        'ID': row['ID'],
        '类型': row['类型'],
        '语言': row['语言'],
        'Prompt': row['Prompt'],
        '模型': 'Qwen',
        '模型输出': row['Qwen输出'],
        '准确性': '',
        '完整性': '',
        '指令遵循': '',
        '幻觉': '',
        '错误类型': '',
        '备注': ''
    })

# 创建DataFrame
eval_df = pd.DataFrame(evaluation_data)

# 保存为Excel
eval_df.to_excel('evaluation_sheet.xlsx', index=False)

print("✓ 优化版评测表格已创建：evaluation_sheet.xlsx")
print(f"✓ 共 {len(eval_df)} 行（20个任务 × 2个模型）")
print("✓ 评测维度：准确性、完整性、指令遵循、幻觉")
print("\n下一步：打开 evaluation_sheet_v2.xlsx 开始人工评测！")

