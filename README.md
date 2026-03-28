# AKShare 学习项目

本项目用于学习和实践 AKShare 金融数据接口库。

## 项目结构

```
akshare-learning/
├── README.md
├── requirements.txt
├── .gitignore
├── data/              # 存储下载的数据
├── notebooks/         # Jupyter Notebook 示例
├── scripts/           # Python 脚本示例
└── tests/             # 测试脚本
```

## 环境设置

### 自动设置（推荐）
运行环境设置脚本，自动完成所有步骤：
```bash
python setup_env.py
```

### 手动设置

1. 创建虚拟环境：
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows
```

2. 安装依赖：
```bash
pip install -r requirements.txt
```

### 故障排除

#### 0. 环境设置失败
如果 `setup_env.py` 失败，建议先删除现有的虚拟环境再重试：
```bash
# 删除虚拟环境目录
rmdir /s /q venv  # Windows
# 或
rm -rf venv       # Linux/Mac

# 重新运行设置脚本
python setup_env.py
```

#### 1. 编码错误（UnicodeDecodeError）
如果遇到 `'gbk' codec can't decode` 错误，请确保 `requirements.txt` 文件使用 UTF-8 编码。

#### 2. 找不到 pip
如果 `setup_env.py` 报告找不到 pip，但虚拟环境已创建：
```bash
# 手动激活虚拟环境后安装
venv\Scripts\activate
pip install -r requirements.txt
```

#### 3. 网络问题
某些包可能需要从国内镜像源安装：
```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

#### 4. 权限问题
在 Linux/Mac 上可能需要使用 `sudo` 或修改权限：
```bash
sudo chmod -R 755 venv
```

## AKShare 简介

AKShare 是一个基于 Python 的开源金融数据接口库，提供了股票、期货、期权、基金、外汇、加密货币等众多金融数据。

## 学习资源

- [AKShare 官方文档](https://www.akshare.xyz/)
- [AKShare GitHub 仓库](https://github.com/akfamily/akshare)
- [AKShare 示例代码](https://github.com/akfamily/akshare/tree/master/examples)

## 示例代码

查看 `notebooks/` 和 `scripts/` 目录中的示例代码。