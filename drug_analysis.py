# -*- coding: utf-8 -*-
"""
实验6 数据处理 —— 药品销售数据分析
数据源：药品销售数据.csv（某药店销售记录，共6536条，含空值）
本程序完成教材提出的4个要求。
"""
import pandas as pd

# 指定编码为 utf-8-sig 以兼容带 BOM 的 CSV 文件
DATA_FILE = "data/药品销售数据.csv"

# ==================== 要求1：读取数据、去除空值、打印第一笔记录 ====================
print("========== 要求1：读取CSV、去除空值、打印第一笔记录 ==========")
# (1) 利用 read_csv() 读取 CSV 文件
data = pd.read_csv(DATA_FILE, encoding="utf-8-sig")
print("原始数据形状：", data.shape)

# (2) 利用 dropna() 去除包含空值的记录
data = data.dropna()
print("去除空值后形状：", data.shape)

# (3) 利用 iloc() 访问 DataFrame 对象，打印第一笔记录
print("第一笔记录：")
print(data.iloc[0])
print()


# ==================== 要求2：统计"实收金额"的5项指标 ====================
print("========== 要求2：统计实收金额的最大值/最小值/均值/和/方差 ==========")
# (1) 通过索引访问某列数据
money = data["实收金额"]
# (2) 利用内置的统计函数进行统计运算
print("最大值：", money.max())
print("最小值：", money.min())
print("均值：", money.mean())
print("和：", money.sum())
print("方差：", money.var())
print()


# ==================== 要求3：计算单价和折扣，添加两列 ====================
print("========== 要求3：计算单价和折扣并添加两列 ==========")
# (1)(2) 使用 apply() + lambda 函数代替循环计算
# 单价 = 应收金额 / 销售数量
data["单价"] = data.apply(lambda x: x["应收金额"] / x["销售数量"], axis=1)
# 折扣 = 实收金额 / 应收金额
data["折扣"] = data.apply(lambda x: x["实收金额"] / x["应收金额"], axis=1)
print("添加'单价'和'折扣'两列后的前5行（显示新增列）：")
show_cols = ["商品名称", "销售数量", "应收金额", "实收金额", "单价", "折扣"]
print(data[show_cols].head())
print()


# ==================== 要求4：按商品名称分组统计总销量并降序排序 ====================
print("========== 要求4：按商品名称分组统计总销量并降序排序 ==========")
# (1) 使用 groupby() 进行分组统计
# (2) 使用 sort_values() 进行排序
sales = data.groupby("商品名称")["销售数量"].sum()
sales_sorted = sales.sort_values(ascending=False)
print("各商品总销量（降序，前10名）：")
print(sales_sorted.head(10))
print("\n商品种类数：", len(sales_sorted))
