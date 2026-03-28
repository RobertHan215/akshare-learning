#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
AKShare 基础测试

测试 AKShare 基本功能是否正常工作
"""

import sys
import os
import unittest

# 添加项目根目录到路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


class TestAKShareImport(unittest.TestCase):
    """测试 AKShare 导入"""

    def test_import_akshare(self):
        """测试导入 AKShare"""
        try:
            import akshare as ak
            self.assertIsNotNone(ak)
            print("✓ AKShare 导入成功")
        except ImportError as e:
            self.fail(f"导入 AKShare 失败: {e}")

    def test_import_pandas(self):
        """测试导入 pandas"""
        try:
            import pandas as pd
            self.assertIsNotNone(pd)
            print("✓ pandas 导入成功")
        except ImportError as e:
            self.fail(f"导入 pandas 失败: {e}")


class TestAKShareBasicFunctions(unittest.TestCase):
    """测试 AKShare 基本功能"""

    def setUp(self):
        """测试前置条件"""
        try:
            import akshare as ak
            self.ak = ak
        except ImportError:
            self.skipTest("AKShare 未安装")

    def test_stock_function_exists(self):
        """测试股票数据函数是否存在"""
        # 检查 stock_zh_a_hist 函数是否存在
        self.assertTrue(hasattr(self.ak, 'stock_zh_a_hist'),
                       "stock_zh_a_hist 函数不存在")

    def test_index_function_exists(self):
        """测试指数数据函数是否存在"""
        # 检查 index_zh_a_hist 函数是否存在
        self.assertTrue(hasattr(self.ak, 'index_zh_a_hist'),
                       "index_zh_a_hist 函数不存在")

    def test_fund_function_exists(self):
        """测试基金数据函数是否存在"""
        # 检查 fund_em_open_fund_info 函数是否存在
        self.assertTrue(hasattr(self.ak, 'fund_em_open_fund_info'),
                       "fund_em_open_fund_info 函数不存在")


class TestEnvironment(unittest.TestCase):
    """测试环境配置"""

    def test_python_version(self):
        """测试 Python 版本"""
        self.assertGreaterEqual(sys.version_info[0], 3,
                               "需要 Python 3.0 或更高版本")
        print(f"✓ Python 版本: {sys.version}")


def run_tests():
    """运行所有测试"""
    # 创建测试套件
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # 添加测试类
    suite.addTests(loader.loadTestsFromTestCase(TestAKShareImport))
    suite.addTests(loader.loadTestsFromTestCase(TestAKShareBasicFunctions))
    suite.addTests(loader.loadTestsFromTestCase(TestEnvironment))

    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    return result.wasSuccessful()


if __name__ == "__main__":
    print("=" * 60)
    print("AKShare 学习项目 - 环境测试")
    print("=" * 60)

    success = run_tests()

    print("=" * 60)
    if success:
        print("所有测试通过！环境配置正确。")
    else:
        print("部分测试失败，请检查环境配置。")
    print("=" * 60)