#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
AKShare 综合数据示例

展示 AKShare 中各种金融数据获取功能，包括期权、外汇、加密货币、债券、宏观经济等
"""

import akshare as ak
import pandas as pd
from datetime import datetime, timedelta


def print_section(title):
    """打印章节标题"""
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def get_option_data():
    """获取期权数据"""
    print_section("1. 期权数据")

    try:
        # 获取期权实时行情
        option_zh_spot_df = ak.option_zh_spot(
            symbol="10003045",  # 50ETF期权
            end_month="2312"  # 2023年12月到期
        )

        print(f"共获取 {len(option_zh_spot_df)} 个期权合约")
        print("\n期权数据列名:")
        print(option_zh_spot_df.columns.tolist())

        # 显示认购和认沽期权
        if not option_zh_spot_df.empty:
            call_options = option_zh_spot_df[option_zh_spot_df['call_put'] == 'C']
            put_options = option_zh_spot_df[option_zh_spot_df['call_put'] == 'P']

            print(f"\n认购期权数量: {len(call_options)}")
            print(f"认沽期权数量: {len(put_options)}")

            # 显示平值期权附近的数据
            if 'strike_price' in option_zh_spot_df.columns:
                atm_options = option_zh_spot_df.head(10)
                print("\n平值期权附近的合约:")
                print(atm_options[['contract_id', 'strike_price', 'call_put', 'latest_price', 'volume']])

        return option_zh_spot_df

    except Exception as e:
        print(f"获取期权数据失败: {e}")
        return None


def get_forex_data():
    """获取外汇数据"""
    print_section("2. 外汇数据")

    try:
        # 获取外汇实时行情
        forex_spot_df = ak.forex_spot()

        print(f"共获取 {len(forex_spot_df)} 种外汇汇率")
        print("\n外汇数据列名:")
        print(forex_spot_df.columns.tolist())

        # 显示主要货币对
        major_pairs = ['USD/CNY', 'EUR/CNY', 'GBP/CNY', 'JPY/CNY', 'HKD/CNY']
        for pair in major_pairs:
            if pair in forex_spot_df['symbol'].values:
                pair_data = forex_spot_df[forex_spot_df['symbol'] == pair].iloc[0]
                print(f"{pair}: 现汇卖出价 = {pair_data.get('ask', 'N/A')}")

        # 获取历史汇率数据
        forex_hist_df = ak.currency_hist(
            symbol="美元人民币",
            period="daily",
            start_date="20240101",
            end_date="20241231"
        )

        print(f"\n美元人民币历史数据: {len(forex_hist_df)} 条")
        if not forex_hist_df.empty:
            print("最新5条数据:")
            print(forex_hist_df.head())

        forex_data = {
            'spot': forex_spot_df,
            'usd_cny_hist': forex_hist_df
        }

        return forex_data

    except Exception as e:
        print(f"获取外汇数据失败: {e}")
        return None


def get_crypto_data():
    """获取加密货币数据"""
    print_section("3. 加密货币数据")

    try:
        # 获取加密货币实时行情
        crypto_spot_df = ak.crypto_spot()

        print(f"共获取 {len(crypto_spot_df)} 种加密货币")
        print("\n加密货币数据列名:")
        print(crypto_spot_df.columns.tolist())

        # 显示主要加密货币
        major_cryptos = ['BTC/USDT', 'ETH/USDT', 'BNB/USDT', 'XRP/USDT']
        for crypto in major_cryptos:
            if crypto in crypto_spot_df['symbol'].values:
                crypto_data = crypto_spot_df[crypto_spot_df['symbol'] == crypto].iloc[0]
                print(f"{crypto}: 价格 = ${float(crypto_data.get('price', 0)):.2f}, "
                      f"24小时涨跌幅 = {float(crypto_data.get('change_percent', 0)):.2f}%")

        # 获取比特币历史数据
        crypto_hist_df = ak.crypto_hist(
            symbol="BTC/USDT",
            period="daily",
            start_date="20240101",
            end_date="20241231"
        )

        print(f"\n比特币历史数据: {len(crypto_hist_df)} 条")
        if not crypto_hist_df.empty:
            print("最新5条数据:")
            print(crypto_hist_df.head())

        crypto_data = {
            'spot': crypto_spot_df,
            'btc_hist': crypto_hist_df
        }

        return crypto_data

    except Exception as e:
        print(f"获取加密货币数据失败: {e}")
        return None


def get_bond_data():
    """获取债券数据"""
    print_section("4. 债券数据")

    try:
        # 获取国债收益率曲线
        bond_zh_hs_df = ak.bond_zh_hs()

        print(f"共获取 {len(bond_zh_hs_df)} 条国债收益率数据")
        print("\n国债收益率数据列名:")
        print(bond_zh_hs_df.columns.tolist())

        # 显示不同期限的国债收益率
        if not bond_zh_hs_df.empty:
            print("\n关键期限国债收益率:")
            key_terms = ['1年', '3年', '5年', '10年', '30年']
            for term in key_terms:
                term_data = bond_zh_hs_df[bond_zh_hs_df['期限'].str.contains(term)]
                if not term_data.empty:
                    latest = term_data.iloc[0]
                    print(f"{term}: {latest.get('收益率', 'N/A')}%")

        # 获取可转债数据
        bond_zh_cov_df = ak.bond_zh_cov()

        print(f"\n可转债数据: {len(bond_zh_cov_df)} 条")
        if not bond_zh_cov_df.empty:
            print("可转债数据列名:")
            print(bond_zh_cov_df.columns.tolist())

            # 显示转股溢价率最低的可转债
            if '转股溢价率' in bond_zh_cov_df.columns:
                bond_zh_cov_df['转股溢价率'] = pd.to_numeric(bond_zh_cov_df['转股溢价率'], errors='coerce')
                low_premium = bond_zh_cov_df.nsmallest(5, '转股溢价率')
                print("\n转股溢价率最低的5只可转债:")
                print(low_premium[['债券代码', '债券简称', '转股溢价率', '正股名称', '纯债价值']])

        bond_data = {
            'treasury_yield': bond_zh_hs_df,
            'convertible_bonds': bond_zh_cov_df
        }

        return bond_data

    except Exception as e:
        print(f"获取债券数据失败: {e}")
        return None


def get_macroeconomic_data():
    """获取宏观经济数据"""
    print_section("5. 宏观经济数据")

    try:
        # 获取CPI数据
        macro_china_cpi_df = ak.macro_china_cpi()

        print(f"CPI数据: {len(macro_china_cpi_df)} 条")
        print("\nCPI数据列名:")
        print(macro_china_cpi_df.columns.tolist())

        if not macro_china_cpi_df.empty:
            print("\n最新CPI数据:")
            print(macro_china_cpi_df.head())

        # 获取PMI数据
        macro_china_pmi_df = ak.macro_china_pmi()

        print(f"\nPMI数据: {len(macro_china_pmi_df)} 条")
        if not macro_china_pmi_df.empty:
            print("最新PMI数据:")
            print(macro_china_pmi_df.head())

        # 获取GDP数据
        macro_china_gdp_df = ak.macro_china_gdp()

        print(f"\nGDP数据: {len(macro_china_gdp_df)} 条")
        if not macro_china_gdp_df.empty:
            print("最新GDP数据:")
            print(macro_china_gdp_df.head())

        macro_data = {
            'cpi': macro_china_cpi_df,
            'pmi': macro_china_pmi_df,
            'gdp': macro_china_gdp_df
        }

        return macro_data

    except Exception as e:
        print(f"获取宏观经济数据失败: {e}")
        return None


def get_industry_data():
    """获取行业数据"""
    print_section("6. 行业数据")

    try:
        # 获取行业板块数据
        stock_sector_spot_df = ak.stock_sector_spot()

        print(f"行业板块数据: {len(stock_sector_spot_df)} 个行业")
        print("\n行业数据列名:")
        print(stock_sector_spot_df.columns.tolist())

        if not stock_sector_spot_df.empty:
            # 显示涨幅前5的行业
            if '涨跌幅' in stock_sector_spot_df.columns:
                top_sectors = stock_sector_spot_df.nlargest(5, '涨跌幅')
                print("\n涨幅前5的行业:")
                print(top_sectors[['板块名称', '涨跌幅', '最新价', '成交量']])

            # 显示成交额前5的行业
            if '成交额' in stock_sector_spot_df.columns:
                top_volume_sectors = stock_sector_spot_df.nlargest(5, '成交额')
                print("\n成交额前5的行业:")
                print(top_volume_sectors[['板块名称', '成交额', '最新价', '涨跌幅']])

        # 获取概念板块数据
        stock_board_concept_spot_df = ak.stock_board_concept_spot()

        print(f"\n概念板块数据: {len(stock_board_concept_spot_df)} 个概念")
        if not stock_board_concept_spot_df.empty:
            print("概念板块数据列名:")
            print(stock_board_concept_spot_df.columns.tolist())

        industry_data = {
            'sectors': stock_sector_spot_df,
            'concepts': stock_board_concept_spot_df
        }

        return industry_data

    except Exception as e:
        print(f"获取行业数据失败: {e}")
        return None


def get_news_sentiment():
    """获取新闻情感数据"""
    print_section("7. 新闻情感数据")

    try:
        # 获取财经新闻
        stock_news_em_df = ak.stock_news_em()

        print(f"财经新闻: {len(stock_news_em_df)} 条")
        print("\n新闻数据列名:")
        print(stock_news_em_df.columns.tolist())

        if not stock_news_em_df.empty:
            # 显示最新5条新闻
            print("\n最新5条财经新闻:")
            for idx, row in stock_news_em_df.head().iterrows():
                print(f"\n{idx + 1}. {row['标题']}")
                print(f"   时间: {row['发布时间']}")
                print(f"   来源: {row['文章来源']}")

        # 获取热搜股票
        stock_hot_search_em_df = ak.stock_hot_search_em()

        print(f"\n热搜股票: {len(stock_hot_search_em_df)} 只")
        if not stock_hot_search_em_df.empty:
            print("热搜股票数据列名:")
            print(stock_hot_search_em_df.columns.tolist())

            # 显示热搜前10的股票
            print("\n热搜前10的股票:")
            print(stock_hot_search_em_df[['代码', '名称', '最新价', '涨跌幅', '搜索次数']].head(10))

        news_data = {
            'news': stock_news_em_df,
            'hot_stocks': stock_hot_search_em_df
        }

        return news_data

    except Exception as e:
        print(f"获取新闻情感数据失败: {e}")
        return None


def analyze_correlation(data_dict):
    """分析不同资产类别的相关性"""
    print_section("8. 资产相关性分析")

    try:
        # 收集不同资产的价格数据
        asset_prices = {}

        # 股票（以沪深300为例）
        try:
            stock_index = ak.index_zh_a_hist(
                symbol="000300",  # 沪深300
                period="daily",
                start_date="20240101",
                end_date="20241231"
            )
            if not stock_index.empty and '收盘' in stock_index.columns:
                asset_prices['沪深300'] = stock_index.set_index('日期')['收盘']
        except:
            pass

        # 债券（以10年期国债收益率为例）
        try:
            bond_yield = ak.bond_zh_hs()
            if not bond_yield.empty and '期限' in bond_yield.columns and '收益率' in bond_yield.columns:
                ten_year = bond_yield[bond_yield['期限'].str.contains('10年')]
                if not ten_year.empty:
                    # 简化处理，取最新值
                    asset_prices['10年国债收益率'] = pd.Series([float(ten_year.iloc[0]['收益率'])], index=[datetime.now().strftime('%Y-%m-%d')])
        except:
            pass

        # 黄金（以AU0期货为例）
        try:
            gold_futures = ak.futures_zh_hist(
                symbol="AU0",
                period="daily",
                start_date="20240101",
                end_date="20241231"
            )
            if not gold_futures.empty and 'close' in gold_futures.columns:
                asset_prices['黄金期货'] = gold_futures.set_index('date')['close']
        except:
            pass

        # 创建相关性矩阵
        if len(asset_prices) >= 2:
            # 合并数据
            price_df = pd.concat(asset_prices, axis=1)
            price_df = price_df.apply(pd.to_numeric, errors='coerce')

            # 计算收益率
            returns_df = price_df.pct_change().dropna()

            if not returns_df.empty and len(returns_df) > 5:
                # 计算相关性矩阵
                correlation_matrix = returns_df.corr()

                print("资产收益率相关性矩阵:")
                print(correlation_matrix.round(3))

                # 找出相关性最高的资产对
                corr_values = correlation_matrix.unstack()
                corr_values = corr_values[corr_values != 1]  # 移除对角线
                if not corr_values.empty:
                    max_corr = corr_values.idxmax()
                    max_corr_value = corr_values.max()
                    min_corr = corr_values.idxmin()
                    min_corr_value = corr_values.min()

                    print(f"\n📊 相关性最高的资产对: {max_corr[0]} 和 {max_corr[1]}")
                    print(f"   相关系数: {max_corr_value:.3f}")

                    print(f"\n📉 相关性最低的资产对: {min_corr[0]} 和 {min_corr[1]}")
                    print(f"   相关系数: {min_corr_value:.3f}")

                return correlation_matrix
            else:
                print("数据不足，无法计算相关性")
                return None
        else:
            print("需要至少2种资产数据才能计算相关性")
            return None

    except Exception as e:
        print(f"分析相关性失败: {e}")
        return None


def save_all_data(data_dict):
    """保存所有数据"""
    print_section("保存数据")

    import os

    saved_files = []

    for category, data in data_dict.items():
        if data is not None:
            category_dir = f"data/{category}"
            os.makedirs(category_dir, exist_ok=True)

            if isinstance(data, dict):
                # 如果是字典，保存每个DataFrame
                for sub_name, df in data.items():
                    if df is not None and not df.empty:
                        filename = f"{category_dir}/{sub_name}.csv"
                        df.to_csv(filename, index=False, encoding='utf-8-sig')
                        saved_files.append(filename)
                        print(f"✓ 保存: {filename}")
            else:
                # 如果是DataFrame
                if not data.empty:
                    filename = f"{category_dir}/{category}.csv"
                    data.to_csv(filename, index=False, encoding='utf-8-sig')
                    saved_files.append(filename)
                    print(f"✓ 保存: {filename}")

    print(f"\n共保存 {len(saved_files)} 个文件到 data/ 目录")


def main():
    """主函数"""
    print("AKShare 综合数据示例")
    print("=" * 60)

    all_data = {}

    try:
        # 1. 期权数据
        option_data = get_option_data()
        all_data['option'] = option_data

        # 2. 外汇数据
        forex_data = get_forex_data()
        all_data['forex'] = forex_data

        # 3. 加密货币数据
        crypto_data = get_crypto_data()
        all_data['crypto'] = crypto_data

        # 4. 债券数据
        bond_data = get_bond_data()
        all_data['bond'] = bond_data

        # 5. 宏观经济数据
        macro_data = get_macroeconomic_data()
        all_data['macro'] = macro_data

        # 6. 行业数据
        industry_data = get_industry_data()
        all_data['industry'] = industry_data

        # 7. 新闻情感数据
        news_data = get_news_sentiment()
        all_data['news'] = news_data

        # 8. 资产相关性分析
        correlation_matrix = analyze_correlation(all_data)
        if correlation_matrix is not None:
            all_data['correlation'] = correlation_matrix

        # 保存所有数据
        save_all_data(all_data)

        print("\n" + "=" * 60)
        print("综合数据示例执行完成！")
        print("=" * 60)

        print("\n📚 数据概览:")
        for category, data in all_data.items():
            if data is not None:
                if isinstance(data, dict):
                    print(f"  {category}: {len(data)} 个子数据集")
                else:
                    if hasattr(data, 'shape'):
                        print(f"  {category}: {data.shape} 形状")
                    else:
                        print(f"  {category}: 已获取")

    except Exception as e:
        print(f"\n执行过程中出现错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()