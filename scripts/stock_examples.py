#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
AKShare 股票数据示例

展示 AKShare 中股票相关的各种数据获取功能
"""

import akshare as ak
import pandas as pd
from datetime import datetime, timedelta


def print_section(title):
    """打印章节标题"""
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def get_stock_list():
    """获取股票列表"""
    print_section("1. 获取股票列表")

    # 获取沪深京 A 股列表
    stock_info_a_code_name_df = ak.stock_info_a_code_name()

    print(f"共获取 {len(stock_info_a_code_name_df)} 只股票")
    print("\n前10只股票:")
    print(stock_info_a_code_name_df.head(10))

    # 按交易所分组
    print("\n按交易所统计:")
    stock_info_a_code_name_df['exchange'] = stock_info_a_code_name_df['code'].apply(
        lambda x: 'SH' if x.startswith('6') else 'SZ' if x.startswith('0') or x.startswith('3') else 'BJ'
    )
    exchange_counts = stock_info_a_code_name_df['exchange'].value_counts()
    print(exchange_counts)

    return stock_info_a_code_name_df


def get_stock_hist_data():
    """获取股票历史数据"""
    print_section("2. 获取股票历史数据")

    # 获取多只股票的历史数据
    stocks = {
        "贵州茅台": "600519",
        "腾讯控股": "00700",  # 港股
        "宁德时代": "300750",
        "中国平安": "601318"
    }

    end_date = datetime.now().strftime("%Y%m%d")
    start_date = (datetime.now() - timedelta(days=365)).strftime("%Y%m%d")

    all_data = {}

    for name, code in stocks.items():
        try:
            stock_df = ak.stock_zh_a_hist(
                symbol=code,
                period="daily",
                start_date=start_date,
                end_date=end_date,
                adjust="hfq"
            )

            if not stock_df.empty:
                stock_df['股票名称'] = name
                stock_df['股票代码'] = code
                all_data[name] = stock_df
                print(f"✓ {name}({code}): {len(stock_df)} 条数据")
            else:
                print(f"✗ {name}({code}): 无数据")

        except Exception as e:
            print(f"✗ {name}({code}): 错误 - {e}")

    return all_data


def get_stock_realtime():
    """获取股票实时数据"""
    print_section("3. 获取股票实时数据")

    try:
        # 获取沪深京 A 股实时行情数据
        stock_zh_a_spot_em_df = ak.stock_zh_a_spot_em()

        print(f"共获取 {len(stock_zh_a_spot_em_df)} 只股票的实时行情")
        print("\n实时行情列名:")
        print(stock_zh_a_spot_em_df.columns.tolist())

        # 显示涨幅前10的股票
        print("\n涨幅前10的股票:")
        top_gainers = stock_zh_a_spot_em_df.nlargest(10, '涨跌幅')
        print(top_gainers[['代码', '名称', '最新价', '涨跌幅', '成交量']])

        # 显示跌幅前10的股票
        print("\n跌幅前10的股票:")
        top_losers = stock_zh_a_spot_em_df.nsmallest(10, '涨跌幅')
        print(top_losers[['代码', '名称', '最新价', '涨跌幅', '成交量']])

        return stock_zh_a_spot_em_df

    except Exception as e:
        print(f"获取实时数据失败: {e}")
        return None


def get_stock_financial():
    """获取股票财务数据"""
    print_section("4. 获取股票财务数据")

    # 获取资产负债表
    try:
        stock_balance_sheet_df = ak.stock_balance_sheet_by_report_em(
            symbol="600519"
        )

        print("贵州茅台资产负债表:")
        print(f"数据形状: {stock_balance_sheet_df.shape}")
        print("\n列名:")
        print(stock_balance_sheet_df.columns.tolist())
        print("\n前5行:")
        print(stock_balance_sheet_df.head())

        return stock_balance_sheet_df

    except Exception as e:
        print(f"获取财务数据失败: {e}")
        return None


def get_stock_news():
    """获取股票新闻"""
    print_section("5. 获取股票新闻")

    try:
        # 获取财经新闻
        stock_news_em_df = ak.stock_news_em()

        print(f"共获取 {len(stock_news_em_df)} 条新闻")
        print("\n最新5条新闻:")
        for idx, row in stock_news_em_df.head().iterrows():
            print(f"\n{idx + 1}. {row['标题']}")
            print(f"   时间: {row['发布时间']}")
            print(f"   链接: {row['链接']}")

        return stock_news_em_df

    except Exception as e:
        print(f"获取新闻失败: {e}")
        return None


def get_stock_indicators():
    """获取股票技术指标"""
    print_section("6. 获取股票技术指标")

    # 计算技术指标示例
    try:
        # 获取贵州茅台历史数据
        stock_df = ak.stock_zh_a_hist(
            symbol="600519",
            period="daily",
            start_date="20230101",
            end_date="20231231",
            adjust="hfq"
        )

        if not stock_df.empty:
            # 计算移动平均线
            stock_df['MA5'] = stock_df['收盘'].rolling(window=5).mean()
            stock_df['MA10'] = stock_df['收盘'].rolling(window=10).mean()
            stock_df['MA20'] = stock_df['收盘'].rolling(window=20).mean()

            # 计算RSI
            delta = stock_df['收盘'].diff()
            gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
            loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
            rs = gain / loss
            stock_df['RSI'] = 100 - (100 / (1 + rs))

            # 计算布林带
            stock_df['Middle Band'] = stock_df['收盘'].rolling(window=20).mean()
            stock_df['Upper Band'] = stock_df['Middle Band'] + 2 * stock_df['收盘'].rolling(window=20).std()
            stock_df['Lower Band'] = stock_df['Middle Band'] - 2 * stock_df['收盘'].rolling(window=20).std()

            print("技术指标计算完成")
            print("\n最后5天的技术指标:")
            print(stock_df[['日期', '收盘', 'MA5', 'MA10', 'MA20', 'RSI', 'Upper Band', 'Middle Band', 'Lower Band']].tail())

            return stock_df
        else:
            print("无数据可用")
            return None

    except Exception as e:
        print(f"计算技术指标失败: {e}")
        return None


def save_stock_data(data_dict):
    """保存股票数据"""
    print_section("保存数据")

    import os

    # 确保data目录存在
    os.makedirs('data/stock', exist_ok=True)

    saved_files = []

    for name, data in data_dict.items():
        if data is not None and not data.empty:
            if isinstance(data, dict):
                # 如果是字典，保存每个DataFrame
                for sub_name, df in data.items():
                    if df is not None and not df.empty:
                        filename = f"data/stock/{sub_name}.csv"
                        df.to_csv(filename, index=False, encoding='utf-8-sig')
                        saved_files.append(filename)
                        print(f"✓ 保存: {filename}")
            else:
                # 如果是DataFrame
                filename = f"data/stock/{name}.csv"
                data.to_csv(filename, index=False, encoding='utf-8-sig')
                saved_files.append(filename)
                print(f"✓ 保存: {filename}")

    print(f"\n共保存 {len(saved_files)} 个文件到 data/stock/ 目录")


def main():
    """主函数"""
    print("AKShare 股票数据示例")
    print("=" * 60)

    all_data = {}

    try:
        # 1. 获取股票列表
        stock_list = get_stock_list()
        all_data['stock_list'] = stock_list

        # 2. 获取股票历史数据
        hist_data = get_stock_hist_data()
        all_data['hist_data'] = hist_data

        # 3. 获取实时数据
        realtime_data = get_stock_realtime()
        all_data['realtime_data'] = realtime_data

        # 4. 获取财务数据
        financial_data = get_stock_financial()
        all_data['financial_data'] = financial_data

        # 5. 获取新闻
        news_data = get_stock_news()
        all_data['news_data'] = news_data

        # 6. 获取技术指标
        indicators_data = get_stock_indicators()
        all_data['indicators_data'] = indicators_data

        # 保存数据
        save_stock_data(all_data)

        print("\n" + "=" * 60)
        print("股票数据示例执行完成！")
        print("=" * 60)

    except Exception as e:
        print(f"\n执行过程中出现错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()