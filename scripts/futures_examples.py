#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
AKShare 期货数据示例

展示 AKShare 中期货相关的各种数据获取功能
"""

import akshare as ak
import pandas as pd
from datetime import datetime, timedelta


def print_section(title):
    """打印章节标题"""
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def get_futures_list():
    """获取期货列表"""
    print_section("1. 获取期货合约列表")

    try:
        # 获取期货合约列表
        futures_zh_spot_df = ak.futures_zh_spot(
            subscribe_list="",  # 空字符串表示获取所有
            market="CF",  # 中国金融期货交易所
            adjust=False
        )

        print(f"共获取 {len(futures_zh_spot_df)} 个期货合约")
        print("\n期货合约数据列名:")
        print(futures_zh_spot_df.columns.tolist())

        # 按交易所统计
        if 'exchange' in futures_zh_spot_df.columns:
            print("\n按交易所统计:")
            exchange_counts = futures_zh_spot_df['exchange'].value_counts()
            print(exchange_counts)

        # 显示前10个合约
        print("\n前10个期货合约:")
        print(futures_zh_spot_df[['symbol', 'name', 'latest_price', 'change_percent', 'volume']].head(10))

        return futures_zh_spot_df

    except Exception as e:
        print(f"获取期货列表失败: {e}")
        return None


def get_futures_hist_data():
    """获取期货历史数据"""
    print_section("2. 获取期货历史数据")

    # 示例期货合约
    futures_contracts = {
        "螺纹钢主力": "RB0",
        "铜主力": "CU0",
        "黄金主力": "AU0",
        "原油主力": "SC0"
    }

    all_futures_data = {}

    end_date = datetime.now().strftime("%Y%m%d")
    start_date = (datetime.now() - timedelta(days=180)).strftime("%Y%m%d")  # 半年数据

    for name, symbol in futures_contracts.items():
        try:
            # 获取期货历史数据
            futures_df = ak.futures_zh_hist(
                symbol=symbol,
                period="daily",
                start_date=start_date,
                end_date=end_date,
                adjust=""
            )

            if not futures_df.empty:
                futures_df['合约名称'] = name
                futures_df['合约代码'] = symbol
                all_futures_data[name] = futures_df
                print(f"✓ {name}({symbol}): {len(futures_df)} 条数据")

                # 显示最新价格
                latest = futures_df.iloc[0] if 'date' in futures_df.columns else futures_df.iloc[-1]
                if 'close' in latest:
                    print(f"  最新收盘价: {latest['close']}")
            else:
                print(f"✗ {name}({symbol}): 无数据")

        except Exception as e:
            print(f"✗ {name}({symbol}): 错误 - {e}")

    return all_futures_data


def get_futures_realtime():
    """获取期货实时数据"""
    print_section("3. 获取期货实时数据")

    try:
        # 获取期货实时行情
        futures_zh_realtime_df = ak.futures_zh_realtime(
            symbol="",  # 空字符串表示获取所有
            market="CFFEX",  # 中国金融期货交易所
            adjust=False
        )

        print(f"共获取 {len(futures_zh_realtime_df)} 个期货合约的实时行情")
        print("\n实时行情列名:")
        print(futures_zh_realtime_df.columns.tolist())

        # 显示涨幅前10的合约
        print("\n涨幅前10的期货合约:")
        if 'change_percent' in futures_zh_realtime_df.columns:
            top_gainers = futures_zh_realtime_df.nlargest(10, 'change_percent')
            print(top_gainers[['symbol', 'name', 'latest_price', 'change_percent', 'volume']])

        # 显示成交量前10的合约
        print("\n成交量前10的期货合约:")
        if 'volume' in futures_zh_realtime_df.columns:
            top_volume = futures_zh_realtime_df.nlargest(10, 'volume')
            print(top_volume[['symbol', 'name', 'latest_price', 'volume', 'open_interest']])

        return futures_zh_realtime_df

    except Exception as e:
        print(f"获取期货实时数据失败: {e}")
        return None


def get_futures_global():
    """获取国际期货数据"""
    print_section("4. 获取国际期货数据")

    try:
        # 获取国际期货实时行情
        futures_global_commodity_df = ak.futures_global_commodity_hist(
            symbol="BZ",  # 布伦特原油
            start_date="20240101",
            end_date="20241231",
            period="daily"
        )

        print("布伦特原油历史数据:")
        print(f"数据形状: {futures_global_commodity_df.shape}")
        print("\n列名:")
        print(futures_global_commodity_df.columns.tolist())
        print("\n前5行:")
        print(futures_global_commodity_df.head())

        # 获取其他国际期货品种
        global_contracts = {
            "黄金": "GC",  # COMEX黄金
            "白银": "SI",  # COMEX白银
            "铜": "HG",    # COMEX铜
        }

        global_data = {}
        global_data['BZ'] = futures_global_commodity_df

        for name, symbol in global_contracts.items():
            try:
                df = ak.futures_global_commodity_hist(
                    symbol=symbol,
                    start_date="20240101",
                    end_date="20241231",
                    period="daily"
                )

                if not df.empty:
                    global_data[symbol] = df
                    print(f"✓ {name}({symbol}): {len(df)} 条数据")
                else:
                    print(f"✗ {name}({symbol}): 无数据")

            except Exception as e:
                print(f"✗ {name}({symbol}): 错误 - {e}")

        return global_data

    except Exception as e:
        print(f"获取国际期货数据失败: {e}")
        return None


def get_futures_index():
    """获取期货指数数据"""
    print_section("5. 获取期货指数数据")

    try:
        # 获取商品指数
        futures_index_df = ak.futures_index_hist(
            symbol="CCI",  # 中证商品期货指数
            start_date="20240101",
            end_date="20241231",
            period="daily"
        )

        print("中证商品期货指数历史数据:")
        print(f"数据形状: {futures_index_df.shape}")
        print("\n列名:")
        print(futures_index_df.columns.tolist())

        # 计算收益率
        if not futures_index_df.empty and 'close' in futures_index_df.columns:
            futures_index_df['收益率'] = futures_index_df['close'].pct_change() * 100
            futures_index_df['累计收益率'] = (1 + futures_index_df['收益率']/100).cumprod() - 1

            print("\n指数表现统计:")
            print(f"起始价格: {futures_index_df['close'].iloc[-1]:.2f}")
            print(f"结束价格: {futures_index_df['close'].iloc[0]:.2f}")
            print(f"总收益率: {futures_index_df['累计收益率'].iloc[0]*100:.2f}%")

        return futures_index_df

    except Exception as e:
        print(f"获取期货指数失败: {e}")
        return None


def get_futures_news():
    """获取期货新闻"""
    print_section("6. 获取期货新闻")

    try:
        # 获取期货新闻
        futures_news_df = ak.futures_news_baidu(
            symbol="",  # 空字符串表示所有
            start_date="20240101",
            end_date="20241231"
        )

        print(f"共获取 {len(futures_news_df)} 条期货新闻")
        print("\n新闻数据列名:")
        print(futures_news_df.columns.tolist())

        # 显示最新5条新闻
        if not futures_news_df.empty:
            print("\n最新5条期货新闻:")
            for idx, row in futures_news_df.head().iterrows():
                print(f"\n{idx + 1}. {row['title']}")
                print(f"   时间: {row['date']}")
                print(f"   来源: {row['source']}")
                if 'content' in row and pd.notna(row['content']):
                    content_preview = str(row['content'])[:100] + "..."
                    print(f"   内容预览: {content_preview}")

        return futures_news_df

    except Exception as e:
        print(f"获取期货新闻失败: {e}")
        return None


def analyze_futures_data(futures_data):
    """分析期货数据"""
    print_section("7. 分析期货数据")

    if not futures_data:
        print("无期货数据可分析")
        return

    analysis_results = []

    for name, df in futures_data.items():
        if df is not None and not df.empty:
            try:
                # 确定价格列
                price_col = 'close' if 'close' in df.columns else 'latest_price' if 'latest_price' in df.columns else None

                if price_col and price_col in df.columns:
                    # 计算基本统计
                    price_series = pd.to_numeric(df[price_col], errors='coerce')
                    price_series = price_series.dropna()

                    if len(price_series) > 1:
                        # 计算收益率
                        returns = price_series.pct_change().dropna()

                        analysis_results.append({
                            '合约名称': name,
                            '数据点数': len(price_series),
                            '最新价格': price_series.iloc[0],
                            '最高价格': price_series.max(),
                            '最低价格': price_series.min(),
                            '平均价格': price_series.mean(),
                            '价格标准差': price_series.std(),
                            '平均日收益率%': returns.mean() * 100,
                            '收益率标准差%': returns.std() * 100,
                            '夏普比率': returns.mean() / returns.std() * (252 ** 0.5) if returns.std() > 0 else 0
                        })

            except Exception as e:
                print(f"分析期货 {name} 时出错: {e}")

    if analysis_results:
        # 创建分析结果DataFrame
        analysis_df = pd.DataFrame(analysis_results)
        print("\n期货数据分析:")
        print(analysis_df.to_string(index=False, float_format="%.2f"))

        # 找出波动率最高的合约
        if not analysis_df.empty and '收益率标准差%' in analysis_df.columns:
            most_volatile = analysis_df.loc[analysis_df['收益率标准差%'].idxmax()]
            print(f"\n📈 波动率最高的合约: {most_volatile['合约名称']}")
            print(f"   波动率: {most_volatile['收益率标准差%']:.2f}%")
            print(f"   夏普比率: {most_volatile['夏普比率']:.2f}")

        return analysis_df
    else:
        print("无法计算期货分析")
        return None


def save_futures_data(data_dict):
    """保存期货数据"""
    print_section("保存数据")

    import os

    # 确保data目录存在
    os.makedirs('data/futures', exist_ok=True)

    saved_files = []

    for name, data in data_dict.items():
        if data is not None:
            if isinstance(data, dict):
                # 如果是字典，保存每个DataFrame
                for sub_name, df in data.items():
                    if df is not None and not df.empty:
                        filename = f"data/futures/{sub_name}.csv"
                        df.to_csv(filename, index=False, encoding='utf-8-sig')
                        saved_files.append(filename)
                        print(f"✓ 保存: {filename}")
            else:
                # 如果是DataFrame
                if not data.empty:
                    filename = f"data/futures/{name}.csv"
                    data.to_csv(filename, index=False, encoding='utf-8-sig')
                    saved_files.append(filename)
                    print(f"✓ 保存: {filename}")

    print(f"\n共保存 {len(saved_files)} 个文件到 data/futures/ 目录")


def main():
    """主函数"""
    print("AKShare 期货数据示例")
    print("=" * 60)

    all_data = {}

    try:
        # 1. 获取期货列表
        futures_list = get_futures_list()
        all_data['futures_list'] = futures_list

        # 2. 获取期货历史数据
        futures_hist_data = get_futures_hist_data()
        all_data['futures_hist_data'] = futures_hist_data

        # 3. 获取期货实时数据
        futures_realtime = get_futures_realtime()
        all_data['futures_realtime'] = futures_realtime

        # 4. 获取国际期货数据
        futures_global = get_futures_global()
        all_data['futures_global'] = futures_global

        # 5. 获取期货指数数据
        futures_index = get_futures_index()
        all_data['futures_index'] = futures_index

        # 6. 获取期货新闻
        futures_news = get_futures_news()
        all_data['futures_news'] = futures_news

        # 7. 分析期货数据
        if futures_hist_data:
            futures_analysis = analyze_futures_data(futures_hist_data)
            all_data['futures_analysis'] = futures_analysis

        # 保存数据
        save_futures_data(all_data)

        print("\n" + "=" * 60)
        print("期货数据示例执行完成！")
        print("=" * 60)

    except Exception as e:
        print(f"\n执行过程中出现错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()