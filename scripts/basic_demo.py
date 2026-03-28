#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
AKShare 基础示例脚本

演示如何使用 AKShare 获取基本的金融数据
"""

import akshare as ak
import pandas as pd
import matplotlib.pyplot as plt


def get_stock_data():
    """获取股票数据示例"""
    print("=" * 50)
    print("1. 获取股票历史数据")
    print("=" * 50)

    # 获取贵州茅台（600519）的历史日线数据
    stock_zh_a_hist_df = ak.stock_zh_a_hist(
        symbol="600519",  # 股票代码
        period="daily",   # 日线数据
        start_date="20240101",
        end_date="20241231",
        adjust="hfq",    # 后复权
    )

    print(f"获取到 {len(stock_zh_a_hist_df)} 条数据")
    print(stock_zh_a_hist_df.head())
    print("\n数据列名:", stock_zh_a_hist_df.columns.tolist())

    return stock_zh_a_hist_df


def get_index_data():
    """获取指数数据示例"""
    print("\n" + "=" * 50)
    print("2. 获取指数数据")
    print("=" * 50)

    # 获取上证指数（000001）历史数据
    index_zh_a_hist_df = ak.index_zh_a_hist(
        symbol="000001",
        period="daily",
        start_date="20240101",
        end_date="20241231",
    )

    print(f"获取到 {len(index_zh_a_hist_df)} 条数据")
    print(index_zh_a_hist_df.head())

    return index_zh_a_hist_df


def get_fund_data():
    """获取基金数据示例"""
    print("\n" + "=" * 50)
    print("3. 获取基金数据")
    print("=" * 50)

    # 获取基金历史净值
    fund_em_open_fund_info_df = ak.fund_em_open_fund_info(
        fund="000001",  # 华夏成长混合
        indicator="单位净值走势",
    )

    print(f"获取到 {len(fund_em_open_fund_info_df)} 条数据")
    print(fund_em_open_fund_info_df.head())

    return fund_em_open_fund_info_df


def visualize_stock_data(stock_df):
    """可视化股票数据"""
    if stock_df is not None and len(stock_df) > 0:
        plt.figure(figsize=(12, 6))

        # 确保日期列是datetime类型
        if '日期' in stock_df.columns:
            stock_df['日期'] = pd.to_datetime(stock_df['日期'])
            stock_df = stock_df.sort_values('日期')

            plt.plot(stock_df['日期'], stock_df['收盘'], label='收盘价', linewidth=2)
            plt.title('贵州茅台 (600519) 股价走势', fontsize=16)
            plt.xlabel('日期', fontsize=12)
            plt.ylabel('收盘价 (后复权)', fontsize=12)
            plt.legend()
            plt.grid(True, alpha=0.3)
            plt.xticks(rotation=45)
            plt.tight_layout()

            # 保存图表
            plt.savefig('data/stock_price_chart.png', dpi=300)
            print("\n图表已保存到: data/stock_price_chart.png")
            plt.show()


def save_data_to_csv(data_dict):
    """将数据保存到CSV文件"""
    import os

    # 确保data目录存在
    os.makedirs('data', exist_ok=True)

    for name, df in data_dict.items():
        if df is not None and len(df) > 0:
            filename = f"data/{name}.csv"
            df.to_csv(filename, index=False, encoding='utf-8-sig')
            print(f"数据已保存到: {filename}")


def main():
    """主函数"""
    print("AKShare 学习示例")
    print("=" * 50)

    # 收集所有数据
    all_data = {}

    try:
        # 获取股票数据
        stock_df = get_stock_data()
        all_data['stock_600519'] = stock_df

        # 获取指数数据
        index_df = get_index_data()
        all_data['index_000001'] = index_df

        # 获取基金数据（可选，有时可能失败）
        try:
            fund_df = get_fund_data()
            all_data['fund_000001'] = fund_df
        except Exception as e:
            print(f"\n获取基金数据时出错: {e}")
            print("跳过基金数据...")

        # 可视化数据
        visualize_stock_data(stock_df)

        # 保存数据到CSV
        save_data_to_csv(all_data)

        print("\n" + "=" * 50)
        print("示例执行完成！")
        print("=" * 50)

    except Exception as e:
        print(f"\n执行过程中出现错误: {e}")
        print("请检查网络连接或AKShare库的安装")


if __name__ == "__main__":
    main()