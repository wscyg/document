# 第三章：开发环境搭建指南

## 学习目标
完成本章学习后，你将能够：
- [ ] 建立完整的Python开发环境（虚拟环境、包管理）
- [ ] 安全管理API密钥和敏感信息
- [ ] 配置开发工具和IDE以提高开发效率
- [ ] 设置调试和测试环境
- [ ] 解决常见的环境配置问题

---

## 3.1 Python环境准备

### 🐍 Python版本要求

**推荐版本**：Python 3.9+ （LangChain要求Python 3.8+，但3.9+更稳定）

#### 检查当前Python版本
```bash
python --version
# 或
python3 --version
```

#### 安装Python（如需要）

**Windows用户**：
```bash
# 使用Chocolatey
choco install python

# 或从官网下载：https://www.python.org/downloads/
```

**macOS用户**：
```bash
# 使用Homebrew
brew install python

# 或使用Pyenv管理多版本
brew install pyenv
pyenv install 3.11.0
pyenv global 3.11.0
```

**Linux用户**：
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install python3 python3-pip

# CentOS/RHEL
sudo yum install python3 python3-pip
```

### 📦 虚拟环境管理

#### 为什么需要虚拟环境？
- **依赖隔离**：不同项目使用不同版本的库
- **环境整洁**：避免全局Python环境混乱
- **部署一致性**：开发和生产环境保持一致

#### 方法1：使用venv（推荐）
```bash
# 创建虚拟环境
python -m venv langchain_env

# 激活虚拟环境
## Windows
langchain_env\Scripts\activate

## macOS/Linux
source langchain_env/bin/activate

# 确认激活（命令行前会显示环境名）
(langchain_env) $ python --version

# 退出虚拟环境
deactivate
```

#### 方法2：使用conda
```bash
# 创建环境
conda create -n langchain_env python=3.11

# 激活环境
conda activate langchain_env

# 退出环境
conda deactivate
```

#### 方法3：使用pipenv（现代化工具）
```bash
# 安装pipenv
pip install pipenv

# 创建项目目录并初始化
mkdir my_langchain_project
cd my_langchain_project
pipenv install

# 激活环境
pipenv shell

# 安装包会自动记录在Pipfile中
pipenv install langchain openai
```

---

## 3.2 核心依赖安装

### 📚 LangChain生态系统

#### 核心包安装
```bash
# 激活虚拟环境后
pip install langchain

# 升级到最新版本
pip install --upgrade langchain
```

#### 模型提供商集成
```bash
# OpenAI
pip install openai

# Anthropic Claude
pip install anthropic

# Google
pip install google-generativeai

# Hugging Face
pip install huggingface_hub transformers

# 本地模型支持
pip install sentence-transformers
```

#### 向量数据库支持
```bash
# Chroma（轻量级，适合开发）
pip install chromadb

# FAISS（Facebook开源）
pip install faiss-cpu
# GPU版本：pip install faiss-gpu

# Pinecone（云端托管）
pip install pinecone-client

# Qdrant（开源向量数据库）
pip install qdrant-client
```

#### 文档处理工具
```bash
# PDF处理
pip install pypdf PyPDF2

# Word文档
pip install python-docx

# Excel文件
pip install openpyxl

# 网页抓取
pip install beautifulsoup4 requests

# 通用文档加载器
pip install unstructured
```

#### 开发和调试工具
```bash
# Jupyter Notebook
pip install jupyter ipykernel

# 代码格式化
pip install black isort

# 类型检查
pip install mypy

# 测试框架
pip install pytest pytest-asyncio

# 环境变量管理
pip install python-dotenv
```

### 📋 依赖管理最佳实践

#### 生成requirements.txt
```bash
# 生成当前环境的所有依赖
pip freeze > requirements.txt

# 从requirements.txt安装
pip install -r requirements.txt
```

#### 示例requirements.txt
```txt
# requirements.txt
langchain==0.1.0
openai==1.3.0
anthropic==0.8.0
chromadb==0.4.15
python-dotenv==1.0.0
jupyter==1.0.0
pytest==7.4.0
black==23.9.0
streamlit==1.28.0
```

---

## 3.3 API密钥管理

### 🔐 安全原则

#### ⚠️ 绝对不要做的事情
```python
# ❌ 千万不要这样写
api_key = "sk-1234567890abcdef"  # 硬编码密钥
openai.api_key = "sk-real-key-here"  # 直接在代码中
```

#### ✅ 正确的做法

### 方法1：使用.env文件（推荐）

#### 创建.env文件
```bash
# 在项目根目录创建.env文件
touch .env
```

#### .env文件内容
```bash
# .env
OPENAI_API_KEY=sk-your-openai-key-here
ANTHROPIC_API_KEY=your-anthropic-key-here
GOOGLE_API_KEY=your-google-key-here
PINECONE_API_KEY=your-pinecone-key-here
PINECONE_ENVIRONMENT=your-pinecone-env

# 数据库配置
DATABASE_URL=postgresql://username:password@localhost:5432/dbname

# 应用配置
DEBUG=True
LOG_LEVEL=INFO
```

#### 在代码中使用
```python
# 加载环境变量
import os
from dotenv import load_dotenv

load_dotenv()  # 加载.env文件

# 安全获取API密钥
openai_api_key = os.getenv("OPENAI_API_KEY")
if not openai_api_key:
    raise ValueError("OPENAI_API_KEY not found in environment variables")

# 使用密钥
from langchain.llms import OpenAI
llm = OpenAI(api_key=openai_api_key)
```

#### 重要：添加到.gitignore
```bash
# .gitignore
.env
*.env
.env.local
.env.*.local
__pycache__/
*.pyc
```

### 方法2：系统环境变量

#### 设置系统环境变量
```bash
# Windows (PowerShell)
$env:OPENAI_API_KEY="your-key-here"

# Windows (Command Prompt) 
set OPENAI_API_KEY=your-key-here

# macOS/Linux (当前会话)
export OPENAI_API_KEY="your-key-here"

# macOS/Linux (永久设置，添加到.bashrc或.zshrc)
echo 'export OPENAI_API_KEY="your-key-here"' >> ~/.bashrc
source ~/.bashrc
```

### 方法3：云服务密钥管理

#### AWS Secrets Manager
```python
import boto3
from botocore.exceptions import ClientError

def get_secret(secret_name):
    session = boto3.session.Session()
    client = session.client('secretsmanager', region_name='us-east-1')
    
    try:
        response = client.get_secret_value(SecretId=secret_name)
        return response['SecretString']
    except ClientError as e:
        raise e

# 使用
openai_key = get_secret("openai-api-key")
```

### 🔑 获取API密钥

#### OpenAI API Key
1. 访问 [OpenAI Platform](https://platform.openai.com/)
2. 注册/登录账号
3. 进入 API Keys 页面
4. 点击 "Create new secret key"
5. 复制密钥（只显示一次，请妥善保存）

#### Anthropic API Key
1. 访问 [Anthropic Console](https://console.anthropic.com/)
2. 注册/登录账号
3. 获取API密钥

#### 其他服务
```python
# Google API Key配置示例
os.environ["GOOGLE_API_KEY"] = "your-google-key"

# Hugging Face Token
os.environ["HUGGINGFACE_API_TOKEN"] = "your-hf-token"
```

---

## 3.4 开发工具配置

### 🛠️ IDE推荐配置

#### Visual Studio Code
**必装扩展**：
```json
{
  "recommendations": [
    "ms-python.python",              // Python支持
    "ms-python.black-formatter",     // 代码格式化
    "ms-python.isort",               // 导入排序
    "ms-python.mypy-type-checker",   // 类型检查
    "ms-toolsai.jupyter",            // Jupyter支持
    "bradlc.vscode-tailwindcss",     // 如果使用Tailwind
    "esbenp.prettier-vscode"         // 前端代码格式化
  ]
}
```

**settings.json配置**：
```json
{
  "python.defaultInterpreterPath": "./langchain_env/bin/python",
  "python.formatting.provider": "black",
  "python.sortImports.provider": "isort",
  "editor.formatOnSave": true,
  "jupyter.askForKernelRestart": false,
  "files.exclude": {
    "**/__pycache__": true,
    "**/*.pyc": true
  }
}
```

#### PyCharm配置
1. **创建新项目**：选择现有的虚拟环境解释器
2. **配置环境变量**：Run Configuration → Environment Variables
3. **启用代码检查**：Settings → Editor → Inspections
4. **配置代码格式化**：Settings → Tools → Black/isort

### 📓 Jupyter Notebook设置

#### 安装和配置
```bash
# 在虚拟环境中安装
pip install jupyter ipykernel

# 将虚拟环境添加到Jupyter
python -m ipykernel install --user --name=langchain_env --display-name="LangChain Environment"

# 启动Jupyter
jupyter notebook
```

#### 有用的Jupyter扩展
```bash
# 安装扩展管理器
pip install jupyter_contrib_nbextensions
jupyter contrib nbextension install --user

# 常用扩展
jupyter nbextension enable --py widgetsnbextension
```

#### Jupyter配置技巧
```python
# 在notebook开头添加
%load_ext autoreload
%autoreload 2

# 设置显示所有输出
from IPython.core.interactiveshell import InteractiveShell
InteractiveShell.ast_node_interactivity = "all"

# 设置matplotlib内联显示
%matplotlib inline
```

---

## 3.5 调试和测试环境

### 🐛 调试配置

#### Python调试器设置
```python
# 使用pdb进行调试
import pdb

def my_function():
    x = 10
    pdb.set_trace()  # 断点
    y = x * 2
    return y

# 运行时会在断点处停止
```

#### VS Code调试配置
创建 `.vscode/launch.json`：
```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Python: Current File",
      "type": "python",
      "request": "launch",
      "program": "${file}",
      "console": "integratedTerminal",
      "env": {
        "OPENAI_API_KEY": "${env:OPENAI_API_KEY}"
      }
    },
    {
      "name": "Python: LangChain App",
      "type": "python", 
      "request": "launch",
      "program": "app.py",
      "args": [],
      "envFile": "${workspaceFolder}/.env"
    }
  ]
}
```

### 🧪 测试框架设置

#### pytest配置
创建 `pytest.ini`：
```ini
[tool:pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short
```

#### 示例测试文件
```python
# tests/test_basic.py
import pytest
import os
from dotenv import load_dotenv
from langchain.llms import OpenAI

load_dotenv()

class TestBasicSetup:
    def test_environment_variables(self):
        """测试环境变量是否正确配置"""
        api_key = os.getenv("OPENAI_API_KEY")
        assert api_key is not None
        assert api_key.startswith("sk-")
    
    def test_langchain_import(self):
        """测试LangChain是否正确安装"""
        try:
            from langchain.llms import OpenAI
            assert True
        except ImportError:
            pytest.fail("LangChain import failed")
    
    @pytest.mark.asyncio
    async def test_api_connection(self):
        """测试API连接是否正常"""
        llm = OpenAI(temperature=0)
        response = llm("Hello, world!")
        assert isinstance(response, str)
        assert len(response) > 0
```

#### 运行测试
```bash
# 运行所有测试
pytest

# 运行特定测试文件
pytest tests/test_basic.py

# 运行时显示输出
pytest -s

# 生成覆盖率报告
pip install pytest-cov
pytest --cov=src tests/
```

---

## 3.6 常见问题解决

### ❌ 问题1：SSL证书错误

#### 错误信息
```
SSL: CERTIFICATE_VERIFY_FAILED
```

#### 解决方案
```python
# 临时解决方案（不推荐用于生产）
import ssl
ssl._create_default_https_context = ssl._create_unverified_context

# 或者更新证书
pip install --upgrade certifi
```

### ❌ 问题2：包版本冲突

#### 错误信息
```
ERROR: pip's dependency resolver does not currently consider pre-releases
```

#### 解决方案
```bash
# 清理pip缓存
pip cache purge

# 重新创建虚拟环境
deactivate
rm -rf langchain_env
python -m venv langchain_env
source langchain_env/bin/activate

# 逐个安装依赖
pip install --upgrade pip
pip install langchain
```

### ❌ 问题3：API配额超限

#### 错误信息
```
RateLimitError: You exceeded your current quota
```

#### 解决方案
```python
# 添加重试机制
from langchain.llms import OpenAI
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=10))
def call_llm_with_retry(llm, prompt):
    return llm(prompt)

# 使用更便宜的模型
llm = OpenAI(model_name="gpt-3.5-turbo", temperature=0)
```

### ❌ 问题4：内存不足

#### 错误信息
```
MemoryError: Unable to allocate array
```

#### 解决方案
```python
# 处理大文档时分块处理
from langchain.text_splitter import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = text_splitter.split_text(large_text)
```

---

## 3.7 验证安装

### ✅ 完整性检查脚本

创建 `check_installation.py`：
```python
#!/usr/bin/env python3
"""
LangChain环境安装验证脚本
"""
import sys
import os
from dotenv import load_dotenv

def check_python_version():
    """检查Python版本"""
    print("🐍 Python版本检查...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 9:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - 版本合适")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} - 版本过低，需要3.9+")
        return False

def check_packages():
    """检查核心包安装"""
    print("\n📦 包安装检查...")
    packages = {
        'langchain': 'LangChain核心库',
        'openai': 'OpenAI API客户端',
        'python-dotenv': '环境变量管理',
        'chromadb': '向量数据库'
    }
    
    success = True
    for package, description in packages.items():
        try:
            __import__(package)
            print(f"✅ {package} - {description}")
        except ImportError:
            print(f"❌ {package} - {description} (未安装)")
            success = False
    
    return success

def check_environment_variables():
    """检查环境变量配置"""
    print("\n🔑 环境变量检查...")
    load_dotenv()
    
    env_vars = {
        'OPENAI_API_KEY': 'OpenAI API密钥',
        # 'ANTHROPIC_API_KEY': 'Anthropic API密钥',
    }
    
    success = True
    for var, description in env_vars.items():
        value = os.getenv(var)
        if value:
            masked_value = value[:8] + "..." + value[-4:] if len(value) > 12 else "***"
            print(f"✅ {var} - {description} ({masked_value})")
        else:
            print(f"⚠️ {var} - {description} (未设置)")
            success = False
    
    return success

def test_basic_functionality():
    """测试基本功能"""
    print("\n🧪 功能测试...")
    
    try:
        from langchain.llms import OpenAI
        from langchain.schema import HumanMessage
        print("✅ LangChain导入成功")
        
        # 测试OpenAI连接（如果有API密钥）
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key:
            try:
                llm = OpenAI(temperature=0, max_tokens=10)
                response = llm("Hello")
                print(f"✅ OpenAI API连接测试成功")
                return True
            except Exception as e:
                print(f"⚠️ OpenAI API连接测试失败: {e}")
                return False
        else:
            print("⚠️ 跳过API连接测试（未配置API密钥）")
            return True
            
    except Exception as e:
        print(f"❌ 功能测试失败: {e}")
        return False

def main():
    """主检查函数"""
    print("🔍 LangChain开发环境检查开始...\n")
    
    checks = [
        check_python_version(),
        check_packages(),
        check_environment_variables(),
        test_basic_functionality()
    ]
    
    print("\n" + "="*50)
    if all(checks):
        print("🎉 所有检查通过！环境配置完成。")
    else:
        print("⚠️ 部分检查未通过，请按提示修复问题。")
        print("\n📖 参考文档：https://python.langchain.com/docs/get_started/installation")

if __name__ == "__main__":
    main()
```

### 运行验证
```bash
python check_installation.py
```

---

## 📚 本章小结

### 环境配置要点
- **Python环境**：3.9+版本，使用虚拟环境隔离依赖
- **核心依赖**：LangChain + 模型提供商 + 向量数据库
- **密钥管理**：使用.env文件，绝不硬编码
- **开发工具**：VS Code/PyCharm + Jupyter + 调试配置

### 安全最佳实践
- ✅ 使用环境变量存储密钥
- ✅ 将.env文件添加到.gitignore
- ✅ 定期轮换API密钥
- ✅ 监控API使用量和费用

### 故障排除策略
- **版本冲突**：重建虚拟环境
- **SSL问题**：更新证书或临时跳过验证
- **API限制**：添加重试机制，使用更便宜的模型
- **内存问题**：分块处理大文档

### 下一步学习
环境搭建完成后，我们已经为LangChain实战做好了充分准备。接下来将开始学习LangChain的**核心组件**，从Models开始深入了解如何构建智能应用。

---

## 🔗 有用链接

### 官方文档
- [LangChain Installation](https://python.langchain.com/docs/get_started/installation)
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Python Virtual Environments](https://docs.python.org/3/tutorial/venv.html)

### 工具和资源
- [Python.org](https://www.python.org/) - Python官网
- [PyPI](https://pypi.org/) - Python包管理
- [Conda](https://docs.conda.io/) - Anaconda包管理
- [VS Code Python](https://code.visualstudio.com/docs/languages/python) - VS Code Python支持

### 社区支持
- [LangChain Discord](https://discord.gg/langchain) - 官方社区
- [Stack Overflow](https://stackoverflow.com/questions/tagged/langchain) - 技术问答
- [GitHub Issues](https://github.com/langchain-ai/langchain/issues) - 问题报告