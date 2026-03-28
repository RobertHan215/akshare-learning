#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
AKShare 基金数据示例

展示 AKShare 中基金相关的各种数据获取功能
"""

import akshare as ak
import pandas as pd


def print_section(title):
    """打印章节标题"""
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def get_fund_list():
    """获取基金列表"""
    print_section("1. 获取基金列表")

    try:
        # 获取开放式基金列表
        fund_em_open_fund_daily_df = ak.fund_em_open_fund_daily()

        print(f"共获取 {len(fund_em_open_fund_daily_df)} 只开放式基金")
        print("\n基金列表列名:")
        print(fund_em_open_fund_daily_df.columns.tolist())

        # 按基金类型统计
        if '基金类型' in fund_em_open_fund_daily_df.columns:
            print("\n按基金类型统计:")
            type_counts = fund_em_open_fund_daily_df['基金类型'].value_counts()
            print(type_counts.head(10))

        # 显示前10只基金
        print("\n前10只基金:")
        print(fund_em_open_fund_daily_df[['基金代码', '基金简称', '单位净值', '日增长率', '基金类型']].head(10))

        return fund_em_open_fund_daily_df

    except Exception as e:
        print(f"获取基金列表失败: {e}")
        return None


def get_fund_hist_data():
    """获取基金历史数据"""
    print_section("2. 获取基金历史数据")

    # 示例基金列表
    funds = {
        "华夏成长混合": "000001",
        "易方达蓝筹精选混合": "005827",
        "招商中证白酒指数": "161725",
        "富国天惠成长混合": "161005"
    }

    all_fund_data = {}

    for name, code in funds.items():
        try:
            # 获取基金历史净值
            fund_df = ak.fund_em_open_fund_info(
                fund=code,
                indicator="单位净值走势"
            )

            if not fund_df.empty:
                fund_df['基金名称'] = name
                fund_df['基金代码'] = code
                all_fund_data[name] = fund_df
                print(f"✓ {name}({code}): {len(fund_df)} 条数据")

                # 显示最新净值
                latest = fund_df.iloc[0] if '净值日期' in fund_df.columns else fund_df.iloc[-1]
                print(f"  最新净值: {latest['单位净值'] if '单位净值' in latest else 'N/A'}")
            else:
                print(f"✗ {name}({code}): 无数据")

        except Exception as e:
            print(f"✗ {name}({code}): 错误 - {e}")

    return all_fund_data


def get_fund_portfolio():
    """获取基金持仓"""
    print_section("3. 获取基金持仓")

    try:
        # 获取基金持仓（以华夏成长混合为例）
        fund_portfolio_df = ak.fund_em_portfolio_hold(
            fund="000001",
            date="2023-12-31"
        )

        print(f"华夏成长混合持仓数据: {len(fund_portfolio_df)} 只股票")
        print("\n持仓列名:")
        print(fund_portfolio_df.columns.tolist())

        # 显示前10大持仓
        print("\n前10大持仓:")
        print(fund_portfolio_df[['股票代码', '股票名称', '占净值比例', '持股数', '持仓市值']].head(10))

        # 计算行业分布
        if '所属行业' in fund_portfolio_df.columns:
            print("\n行业分布:")
            industry_dist = fund_portfolio_df.groupby('所属行业')['占净值比例'].sum().sort_values(ascending=False)
            print(industry_dist.head(10))

        return fund_portfolio_df

    except Exception as e:
        print(f"获取基金持仓失败: {e}")
        return None


def get_fund_rating():
    """获取基金评级"""
    print_section("4. 获取基金评级")

    try:
        # 获取基金评级
        fund_rating_df = ak.fund_em_rating_all()

        print(f"共获取 {len(fund_rating_df)} 只基金的评级")
        print("\n评级数据列名:")
        print(fund_rating_df.columns.tolist())

        # 显示五星级基金
        five_star_funds = fund_rating_df[fund_rating_df['评级'] == '★★★★★']
        print(f"\n五星级基金数量: {len(five_star_funds)}")

        if not five_star_funds.empty:
            print("\n五星级基金示例:")
            print(five_star_funds[['基金代码', '基金简称', '基金类型', '评级', '评级日期']].head(10))

        # 按基金公司统计
        if '基金管理人' in fund_rating_df.columns:
            print("\n各基金公司五星级基金数量:")
            company_stats = five_star_funds['基金管理人'].value_counts().head(10)
            print(company_stats)

        return fund_rating_df

    except Exception as e:
        print(f"获取基金评级失败: {e}")
        return None


def get_fund_manager():
    """获取基金经理信息"""
    print_section("5. 获取基金经理信息")

    try:
        # 获取基金经理列表
        fund_manager_df = ak.fund_em_manager()

        print(f"共获取 {len(fund_manager_df)} 位基金经理信息")
        print("\n基金经理数据列名:")
        print(fund_manager_df.columns.tolist())

        # 显示任职时间最长的基金经理
        if '任职时间' in fund_manager_df.columns:
            # 将任职时间转换为数值（天数）
            import datetime
            fund_manager_df['任职天数'] = pd.to_datetime('today') - pd.to_datetime(fund_manager_df['任职时间'])
            fund_manager_df['任职天数'] = fund_manager_df['任职天数'].dt.days

            print("\n任职时间最长的10位基金经理:")
            top_managers = fund_manager_df.nlargest(10, '任职天数')
            print(top_managers[['姓名', '所属公司', '任职时间', '任职天数', '现任基金']])

        # 统计各基金公司的基金经理数量
        if '所属公司' in fund_manager_df.columns:
            print("\n各基金公司基金经理数量:")
            company_counts = fund_manager_df['所属公司'].value_counts().head(10)
            print(company_counts)

        return fund_manager_df

    except Exception as e:
        print(f"获取基金经理信息失败: {e}")
        return None


def get_fund_company():
    """获取基金公司信息"""
    print_section("6. 获取基金公司信息")

    try:
        # 获取基金公司列表
        fund_company_df = ak.fund_em_company_info()

        print(f"共获取 {len(fund_company_df)} 家基金公司信息")
        print("\n基金公司数据列名:")
        print(fund_company_df.columns.tolist())

        # 显示管理规模最大的基金公司
        if '管理规模' in fund_company_df.columns:
            # 清理管理规模数据
            import re

            def parse_scale(scale_str):
                if pd.isna(scale_str):
                    return 0
                # 提取数字和单位
                match = re.search(r'([\d.]+)([万亿]?)', str(scale_str))
                if match:
                    num = float(match.group(1))
                    unit = match.group(2)
                    if unit == '万亿':
                        return num * 10000  # 转换为亿元
                    elif unit == '亿':
                        return num
                    elif unit == '万':
                        return num / 10000
                return 0

            fund_company_df['管理规模_数值'] = fund_company_df['管理规模'].apply(parse_scale)

            print("\n管理规模前10的基金公司:")
            top_companies = fund_company_df.nlargest(10, '管理规模_数值')
            print(top_companies[['公司名称', '管理规模', '管理规模_数值', '基金数量', '经理人数']])

        return fund_company_df

    except Exception as e:
        print(f"获取基金公司信息失败: {e}")
        return None


def analyze_fund_performance(fund_data):
    """分析基金表现"""
    print_section("7. 分析基金表现")

    if not fund_data:
        print("无基金数据可分析")
        return

    performance_stats = []

    for name, df in fund_data.items():
        if df is not None and not df.empty:
            try:
                # 确保有净值数据
                if '单位净值' in df.columns and '净值日期' in df.columns:
                    # 按日期排序
                    df_sorted = df.sort_values('净值日期')

                    # 计算累计收益率
                    start_nav = df_sorted['单位净值'].iloc[-1]  # 最早的数据
                    end_nav = df_sorted['单位净值'].iloc[0]   # 最新的数据
                    total_return = (end_nav - start_nav) / start_nav * 100

                    # 计算年化收益率（假设数据覆盖一年）
                    days = (pd.to_datetime(df_sorted['净值日期'].iloc[0]) -
                           pd.to_datetime(df_sorted['净值日期'].iloc[-1])).days
                    annual_return = (1 + total_return/100) ** (365/days) - 1 if days > 0 else 0

                    # 计算波动率（日收益率标准差）
                    df_sorted['日收益率'] = df_sorted['单位净值'].pct_change()
                    volatility = df_sorted['日收益率'].std() * (252 ** 0.5) * 100  # 年化波动率

                    performance_stats.append({
                        '基金名称': name,
                        '数据点数': len(df),
                        '累计收益率%': round(total_return, 2),
                        '年化收益率%': round(annual_return * 100, 2),
                        '年化波动率%': round(volatility, 2),
                        '开始日期': df_sorted['净值日期'].iloc[-1],
                        '结束日期': df_sorted['净值日期'].iloc[0]
                    })

            except Exception as e:
                print(f"分析基金 {name} 时出错: {e}")

    if performance_stats:
        # 创建性能统计DataFrame
        perf_df = pd.DataFrame(performance_stats)
        print("\n基金表现分析:")
        print(perf_df.to_string(index=False))

        # 找出表现最好的基金
        if not perf_df.empty:
            best_fund = perf_df.loc[perf_df['年化收益率%'].idxmax()]
            print(f"\n🏆 表现最好的基金: {best_fund['基金名称']}")
            print(f"   年化收益率: {best_fund['年化收益率%']}%")
            print(f"   累计收益率: {best_fund['累计收益率%']}%")
            print(f"   波动率: {best_fund['年化波动率%']}%")

        return perf_df
    else:
        print("无法计算基金表现")
        return None


def save_fund_data(data_dict):
    """保存基金数据"""
    print_section("保存数据")

    import os

    # 确保data目录存在
    os.makedirs('data/fund', exist_ok=True)

    saved_files = []

    for name, data in data_dict.items():
        if data is not None:
            if isinstance(data, dict):
                # 如果是字典，保存每个DataFrame
                for sub_name, df in data.items():
                    if df is not None and not df.empty:
                        filename = f"data/fund/{sub_name}.csv"
                        df.to_csv(filename, index=False, encoding='utf-8-sig')
                        saved_files.append(filename)
                        print(f"✓ 保存: {filename}")
            else:
                # 如果是DataFrame
                if not data.empty:
                    filename = f"data/fund/{name}.csv"
                    data.to_csv(filename, index=False, encoding='utf-8-sig')
                    saved_files.append(filename)
                    print(f"✓ 保存: {filename}")

    print(f"\n共保存 {len(saved_files)} 个文件到 data/fund/ 目录")


def main():
    """主函数"""
    print("AKShare 基金数据示例")
    print("=" * 60)

    all_data = {}

    try:
        # 1. 获取基金列表
        fund_list = get_fund_list()
        all_data['fund_list'] = fund_list

        # 2. 获取基金历史数据
        fund_hist_data = get_fund_hist_data()
        all_data['fund_hist_data'] = fund_hist_data

        # 3. 获取基金持仓
        fund_portfolio = get_fund_portfolio()
        all_data['fund_portfolio'] = fund_portfolio

        # 4. 获取基金评级
        fund_rating = get_fund_rating()
        all_data['fund_rating'] = fund_rating

        # 5. 获取基金经理信息
        fund_manager = get_fund_manager()
        all_data['fund_manager'] = fund_manager

        # 6. 获取基金公司信息
        fund_company = get_fund_company()
        all_data['fund_company'] = fund_company

        # 7. 分析基金表现
        if fund_hist_data:
            fund_performance = analyze_fund_performance(fund_hist_data)
            all_data['fund_performance'] = fund_performance

        # 保存数据
        save_fund_data(all_data)

        print("\n" + "=" * 60)
        print("基金数据示例执行完成！")
        print("=" * 60)

    except Exception as e:
        print(f"\n执行过程中出现错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()