#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
环境设置脚本

用于快速设置 AKShare 学习项目的开发环境
"""

import os
import sys
import subprocess
import platform


def print_header(text):
    """打印标题"""
    print("\n" + "=" * 60)
    print(text)
    print("=" * 60)


def run_command(command, description):
    """运行命令并显示结果"""
    print(f"\n▶ {description}")
    print(f"  命令: {command}")

    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            capture_output=True,
            text=True
        )
        print("  ✓ 成功")
        if result.stdout.strip():
            print(f"  输出: {result.stdout.strip()}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"  ✗ 失败: {e}")
        if e.stderr:
            print(f"  错误: {e.stderr.strip()}")
        return False


def check_python_version():
    """检查 Python 版本"""
    print_header("检查 Python 版本")

    version = platform.python_version()
    major, minor, _ = map(int, version.split('.'))

    print(f"当前 Python 版本: {version}")

    if major < 3 or (major == 3 and minor < 7):
        print(f"✗ 需要 Python 3.7 或更高版本，当前版本 {version} 不满足要求")
        return False
    else:
        print("✓ Python 版本符合要求")
        return True


def create_virtual_environment():
    """创建虚拟环境"""
    print_header("创建虚拟环境")

    venv_dir = "venv"

    if os.path.exists(venv_dir):
        print(f"虚拟环境目录 '{venv_dir}' 已存在")
        choice = input("是否重新创建？(y/N): ").strip().lower()
        if choice != 'y':
            print("使用现有虚拟环境")
            return True

        # 删除现有虚拟环境
        print(f"删除现有虚拟环境: {venv_dir}")
        import shutil
        try:
            shutil.rmtree(venv_dir)
            print("✓ 删除成功")
        except Exception as e:
            print(f"✗ 删除失败: {e}")
            return False

    # 创建虚拟环境
    system = platform.system()
    python_cmd = sys.executable

    print(f"使用 Python: {python_cmd}")
    print(f"创建虚拟环境到: {venv_dir}")

    success = run_command(
        f'"{python_cmd}" -m venv "{venv_dir}"',
        "创建虚拟环境"
    )

    if success:
        print("\n虚拟环境创建成功！")
        print(f"激活命令:")
        if system == "Windows":
            print(f"  {venv_dir}\\Scripts\\activate")
        else:
            print(f"  source {venv_dir}/bin/activate")
        return True
    else:
        return False


def install_dependencies():
    """安装依赖包"""
    print_header("安装依赖包")

    # 检查虚拟环境
    venv_dir = "venv"
    if not os.path.exists(venv_dir):
        print("虚拟环境不存在，请先创建虚拟环境")
        return False

    # 确定 pip 路径
    system = platform.system()

    # Windows 系统
    if system == "Windows":
        scripts_dir = os.path.join(venv_dir, "Scripts")
        # 检查可能的 pip 可执行文件
        pip_candidates = ["pip.exe", "pip3.exe", "pip3.11.exe", "pip"]
        pip_path = None

        for candidate in pip_candidates:
            candidate_path = os.path.join(scripts_dir, candidate)
            if os.path.exists(candidate_path):
                pip_path = candidate_path
                break

        if not pip_path:
            print(f"在 {scripts_dir} 中找不到 pip 可执行文件")
            print(f"目录内容: {os.listdir(scripts_dir) if os.path.exists(scripts_dir) else '目录不存在'}")
            return False
    else:
        # Linux/Mac 系统
        bin_dir = os.path.join(venv_dir, "bin")
        pip_candidates = ["pip", "pip3", "pip3.11"]
        pip_path = None

        for candidate in pip_candidates:
            candidate_path = os.path.join(bin_dir, candidate)
            if os.path.exists(candidate_path):
                pip_path = candidate_path
                break

        if not pip_path:
            print(f"在 {bin_dir} 中找不到 pip 可执行文件")
            return False

    print(f"找到 pip: {pip_path}")

    # 升级 pip
    print(f"\n▶ 升级 pip")
    print(f"  命令: {pip_path} install --upgrade pip")

    # 直接使用 subprocess 调用，避免路径问题
    try:
        subprocess.run([pip_path, "install", "--upgrade", "pip"],
                      check=True, capture_output=True, text=True)
        print("  ✓ pip 升级成功")
    except subprocess.CalledProcessError as e:
        print(f"  ✗ pip 升级失败: {e}")
        # 继续尝试安装依赖，可能 pip 已经是最新版

    # 安装 requirements.txt 中的依赖
    if os.path.exists("requirements.txt"):
        print(f"\n▶ 安装项目依赖")
        print(f"  命令: {pip_path} install -r requirements.txt")

        try:
            result = subprocess.run([pip_path, "install", "-r", "requirements.txt"],
                                  check=True, capture_output=True, text=True)
            print("  ✓ 所有依赖安装完成！")
            if result.stdout.strip():
                print(f"  输出: {result.stdout.strip()[:200]}...")  # 只显示前200字符
            return True
        except subprocess.CalledProcessError as e:
            print(f"  ✗ 安装依赖失败: {e}")
            if e.stderr:
                print(f"  错误: {e.stderr.strip()[:500]}")  # 只显示前500字符
            return False
    else:
        print("✗ 找不到 requirements.txt 文件")
        return False


def verify_installation():
    """验证安装"""
    print_header("验证安装")

    # 在虚拟环境中运行测试
    system = platform.system()
    if system == "Windows":
        python_path = os.path.join("venv", "Scripts", "python")
    else:
        python_path = os.path.join("venv", "bin", "python")

    if not os.path.exists(python_path):
        print(f"找不到虚拟环境 Python: {python_path}")
        return False

    # 运行测试
    test_script = "tests/test_basic.py"
    if os.path.exists(test_script):
        success = run_command(
            f'"{python_path}" {test_script}',
            "运行环境测试"
        )
        return success
    else:
        print(f"找不到测试脚本: {test_script}")
        return False


def main():
    """主函数"""
    print_header("AKShare 学习项目 - 环境设置")

    steps = [
        ("检查 Python 版本", check_python_version),
        ("创建虚拟环境", create_virtual_environment),
        ("安装依赖包", install_dependencies),
        ("验证安装", verify_installation),
    ]

    all_success = True

    for step_name, step_func in steps:
        print_header(f"步骤: {step_name}")
        if not step_func():
            print(f"✗ {step_name} 失败")
            all_success = False
            break
        else:
            print(f"✓ {step_name} 完成")

    print_header("环境设置完成")

    if all_success:
        print("🎉 所有步骤完成！环境已准备就绪。")
        print("\n下一步：")
        print("1. 激活虚拟环境：")
        if platform.system() == "Windows":
            print("   venv\\Scripts\\activate")
        else:
            print("   source venv/bin/activate")
        print("\n2. 运行示例脚本：")
        print("   python scripts/basic_demo.py")
        print("\n3. 启动 Jupyter Notebook：")
        print("   jupyter notebook notebooks/basic_tutorial.ipynb")
    else:
        print("⚠️ 环境设置过程中遇到问题，请检查上述错误信息。")

    return all_success


if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⚠️ 用户中断操作")
        sys.exit(1)