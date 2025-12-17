#!/bin/bash

echo "🚀 启动 Transformer 交互式可视化平台..."
echo ""

# 检查是否已安装依赖
if [ ! -d "node_modules" ]; then
    echo "📦 首次运行，正在安装依赖..."
    npm install
    echo ""
fi

# 构建 TypeScript 代码
echo "🔨 构建 TypeScript 代码..."
npm run build

echo ""
echo "✅ 构建完成！"
echo ""

# 启动本地服务器
echo "🌐 启动本地服务器..."
echo ""
echo "========================================="
echo "📍 访问地址: http://localhost:8071"
echo "========================================="
echo ""
echo "按 Ctrl+C 停止服务器"
echo ""

# 使用 Python 启动简单的 HTTP 服务器
if command -v python3 &> /dev/null; then
    python3 -m http.server 8071
elif command -v python &> /dev/null; then
    python -m SimpleHTTPServer 8071
else
    echo "❌ 需要 Python 来启动服务器"
    echo "你可以直接在浏览器中打开 index.html 文件"
    echo "文件路径: $(pwd)/index.html"
fi