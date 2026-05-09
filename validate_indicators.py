import pandas as pd
import numpy as np
from indicators.ma import calculate_ma
from indicators.bollinger import calculate_bollinger
from indicators.macd import calculate_macd
from indicators.rsi import calculate_rsi

print("=" * 60)
print("指标计算逻辑验证")
print("=" * 60)

np.random.seed(42)
prices = pd.Series(np.linspace(100, 200, 100) + np.random.randn(100) * 2)

print("\n【1】MA 计算验证 (MA5, MA20, MA60)")
print("-" * 40)

ma5 = calculate_ma(prices, 5)
ma20 = calculate_ma(prices, 20)
ma60 = calculate_ma(prices, 60)

print(f"MA5 前6天: {prices.iloc[:6].values}")
print(f"MA5 手动计算第5天 (索引4-0): {(prices.iloc[0:5].mean())}")
print(f"MA5 计算结果第5天 (索引4): {ma5.iloc[4]}")
print(f"验证通过: {abs(ma5.iloc[4] - prices.iloc[0:5].mean()) < 1e-10}")

print(f"\nMA5 前4个值是否为NaN: {ma5.iloc[:4].isna().all()}")
print(f"MA20 前19个值是否为NaN: {ma20.iloc[:19].isna().all()}")
print(f"MA60 前59个值是否为NaN: {ma60.iloc[:59].isna().all()}")
print(f"MA5 名称: {ma5.name}")
print(f"MA20 名称: {ma20.name}")
print(f"MA60 名称: {ma60.name}")

print("\n【2】布林带计算验证 (20周期, 2σ)")
print("-" * 40)

bb = calculate_bollinger(prices, window=20, std_dev=2.0)
test_idx = 25

middle_manual = prices.iloc[test_idx-19:test_idx+1].mean()
std_manual = prices.iloc[test_idx-19:test_idx+1].std(ddof=0)
upper_manual = middle_manual + 2.0 * std_manual
lower_manual = middle_manual - 2.0 * std_manual

print(f"索引 {test_idx}:")
print(f"  手动计算中轨: {middle_manual}")
print(f"  函数计算中轨: {bb['middle'].iloc[test_idx]}")
print(f"  中轨验证通过: {abs(bb['middle'].iloc[test_idx] - middle_manual) < 1e-10}")
print(f"\n  手动计算标准差: {std_manual}")
print(f"  手动计算上轨 (2σ): {upper_manual}")
print(f"  函数计算上轨: {bb['upper'].iloc[test_idx]}")
print(f"  上轨验证通过: {abs(bb['upper'].iloc[test_idx] - upper_manual) < 1e-10}")
print(f"\n  手动计算下轨 (2σ): {lower_manual}")
print(f"  函数计算下轨: {bb['lower'].iloc[test_idx]}")
print(f"  下轨验证通过: {abs(bb['lower'].iloc[test_idx] - lower_manual) < 1e-10}")

print(f"\n布林带名称:")
print(f"  中轨: {bb['middle'].name}")
print(f"  上轨: {bb['upper'].name}")
print(f"  下轨: {bb['lower'].name}")

print("\n【3】MACD 计算验证 (12, 26, 9)")
print("-" * 40)

macd = calculate_macd(prices, fast=12, slow=26, signal=9)

print("MACD 组成部分:")
print(f"  DIF 名称: {macd['dif'].name}")
print(f"  DEA 名称: {macd['dea'].name}")
print(f"  MACD_HIST 名称: {macd['histogram'].name}")

print("\nMACD 公式验证 (histogram = 2 * (DIF - DEA)):")
non_na_idx = macd['dif'].dropna().index[0]
test_idx = non_na_idx + 10
dif_val = macd['dif'].iloc[test_idx]
dea_val = macd['dea'].iloc[test_idx]
hist_calc = 2 * (dif_val - dea_val)
hist_val = macd['histogram'].iloc[test_idx]

print(f"  DIF[{test_idx}] = {dif_val}")
print(f"  DEA[{test_idx}] = {dea_val}")
print(f"  2*(DIF-DEA) = {hist_calc}")
print(f"  histogram[{test_idx}] = {hist_val}")
print(f"  验证通过: {abs(hist_calc - hist_val) < 1e-10}")

print("\nMACD 红绿柱着色逻辑验证:")
hist_values = macd['histogram'].dropna()
positive_count = (hist_values >= 0).sum()
negative_count = (hist_values < 0).sum()
print(f"  正值(红柱)数量: {positive_count}")
print(f"  负值(绿柱)数量: {negative_count}")
print(f"  着色规则: histogram >= 0 → 红, histogram < 0 → 绿")

print("\n【4】RSI 计算验证 (14周期)")
print("-" * 40)

rsi = calculate_rsi(prices, window=14)

print(f"RSI 名称: {rsi.name}")
print(f"RSI 范围检查:")
print(f"  最小值: {rsi.min()}")
print(f"  最大值: {rsi.max()}")
print(f"  所有值在 [0, 100] 范围内: {rsi.dropna().between(0, 100).all()}")

print(f"\n超买/超卖线验证:")
overbought = 70
oversold = 30
above_70 = (rsi.dropna() > overbought).sum()
below_30 = (rsi.dropna() < oversold).sum()
between_30_70 = ((rsi.dropna() >= oversold) & (rsi.dropna() <= overbought)).sum()

print(f"  超买(>70)数量: {above_70}")
print(f"  超卖(<30)数量: {below_30}")
print(f"  中性区间(30-70)数量: {between_30_70}")
print(f"  高亮规则: [0, 30] 绿色背景, [70, 100] 红色背景")

print("\n" + "=" * 60)
print("所有指标计算逻辑验证完成!")
print("=" * 60)
