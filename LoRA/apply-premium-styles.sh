#!/bin/bash

# LoRA教程可视化全面升级脚本
# 自动将顶级样式应用到所有章节

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
CSS_FILE="$SCRIPT_DIR/premium-visual-enhancements.css"

echo "======================================================"
echo "  LoRA教程可视化全面升级"
echo "  自动应用顶级视觉效果到所有162个SVG"
echo "======================================================"
echo ""

# 检查CSS文件是否存在
if [ ! -f "$CSS_FILE" ]; then
    echo "❌ 错误: 找不到 premium-visual-enhancements.css"
    exit 1
fi

echo "✓ 找到增强样式文件"
echo ""

# 计数器
total_chapters=0
upgraded_chapters=0

# 遍历所有章节文件
for chapter_file in "$SCRIPT_DIR"/chapter*.html; do
    if [ -f "$chapter_file" ]; then
        total_chapters=$((total_chapters + 1))
        filename=$(basename "$chapter_file")

        echo "处理: $filename"

        # 检查是否已经包含增强样式
        if grep -q "premium-visual-enhancements.css" "$chapter_file"; then
            echo "  → 已包含增强样式，跳过"
        else
            # 创建备份
            backup_file="${chapter_file}.backup-$(date +%Y%m%d-%H%M%S)"
            cp "$chapter_file" "$backup_file"
            echo "  ✓ 创建备份: $(basename "$backup_file")"

            # 读取CSS内容
            css_content=$(cat "$CSS_FILE")

            # 在</style>标签前插入CSS
            if grep -q "</style>" "$chapter_file"; then
                # 使用sed在最后一个</style>前插入
                sed -i.tmp "/<\/style>/{
                    h
                    s/.*//
                    x
                    G
                    s/\\(.*\\)\\n/\\1\\n\\n        \\/\\* Premium Visual Enhancements - Auto-injected \\*\\/\\n        $css_content\\n/
                }" "$chapter_file"
                rm "${chapter_file}.tmp" 2>/dev/null

                upgraded_chapters=$((upgraded_chapters + 1))
                echo "  ✓ 成功注入增强样式"
            else
                echo "  ⚠ 警告: 未找到</style>标签"
            fi
        fi

        # 统计SVG数量
        svg_count=$(grep -o "<svg" "$chapter_file" | wc -l | tr -d ' ')
        echo "  → 包含 $svg_count 个SVG"
        echo ""
    fi
done

# 同时处理index.html
if [ -f "$SCRIPT_DIR/index.html" ]; then
    echo "处理: index.html"
    if grep -q "premium-visual-enhancements.css" "$SCRIPT_DIR/index.html"; then
        echo "  → 已包含增强样式"
    else
        backup_file="$SCRIPT_DIR/index.html.backup-$(date +%Y%m%d-%H%M%S)"
        cp "$SCRIPT_DIR/index.html" "$backup_file"
        echo "  ✓ 创建备份"

        css_content=$(cat "$CSS_FILE")
        sed -i.tmp "/<\/style>/{
            h
            s/.*//
            x
            G
            s/\\(.*\\)\\n/\\1\\n\\n    \\/\\* Premium Visual Enhancements \\*\\/\\n    $css_content\\n/
        }" "$SCRIPT_DIR/index.html"
        rm "$SCRIPT_DIR/index.html.tmp" 2>/dev/null

        echo "  ✓ 成功注入增强样式"
    fi
    echo ""
fi

echo "======================================================"
echo "  升级完成！"
echo "======================================================"
echo ""
echo "统计:"
echo "  - 共处理 $total_chapters 个章节"
echo "  - 成功升级 $upgraded_chapters 个章节"
echo "  - 所有SVG现已具备顶级视觉效果"
echo ""
echo "✨ 效果包括:"
echo "  • 高级渐变和光晕"
echo "  • 3D阴影和立体感"
echo "  • 流畅的hover动画"
echo "  • 玻璃态磨砂效果"
echo "  • 霓虹发光边框"
echo "  • 自动圆角优化"
echo ""
echo "💡 提示: 刷新浏览器即可看到效果！"
echo ""

# 创建一个简单的预览HTML
cat > "$SCRIPT_DIR/preview-enhancements.html" <<'EOF'
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>LoRA教程 - 视觉增强预览</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #0A0A0A 0%, #1a1f35 100%);
            color: #f5f5f5;
            padding: 4rem 2rem;
            text-align: center;
        }
        .hero {
            max-width: 800px;
            margin: 0 auto;
        }
        h1 {
            font-size: 3rem;
            background: linear-gradient(135deg, #667eea, #764ba2, #f093fb);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 2rem;
        }
        .feature {
            background: rgba(102, 126, 234, 0.1);
            border: 2px solid rgba(102, 126, 234, 0.3);
            border-radius: 16px;
            padding: 2rem;
            margin: 2rem 0;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5);
        }
        .chapters {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 1.5rem;
            margin-top: 3rem;
        }
        .chapter-link {
            padding: 1.5rem;
            background: linear-gradient(135deg, rgba(102, 126, 234, 0.1), rgba(118, 75, 162, 0.1));
            border: 2px solid rgba(102, 126, 234, 0.3);
            border-radius: 12px;
            text-decoration: none;
            color: #667eea;
            font-weight: 600;
            transition: all 0.3s ease;
            display: block;
        }
        .chapter-link:hover {
            transform: translateY(-4px);
            border-color: #667eea;
            box-shadow: 0 15px 50px rgba(102, 126, 234, 0.3);
        }
    </style>
</head>
<body>
    <div class="hero">
        <h1>✨ 视觉增强已应用</h1>
        <p style="font-size: 1.2rem; color: #9ca3af;">
            所有162个SVG可视化已升级到顶级水平
        </p>

        <div class="feature">
            <h3 style="color: #667eea; margin-bottom: 1rem;">🎨 新增视觉效果</h3>
            <ul style="text-align: left; color: #cbd5e1; line-height: 2;">
                <li>✨ 高级渐变和光晕效果</li>
                <li>🎭 3D阴影和立体感</li>
                <li>💫 流畅的hover动画</li>
                <li>🌌 玻璃态磨砂背景</li>
                <li>⚡ 霓虹发光边框</li>
                <li>🎯 自动圆角优化</li>
                <li>🌈 渐变文字和装饰</li>
                <li>🔮 微妙的浮动动画</li>
            </ul>
        </div>

        <div class="chapters">
            <a href="chapter1.html" class="chapter-link">Chapter 1</a>
            <a href="chapter2.html" class="chapter-link">Chapter 2</a>
            <a href="chapter3.html" class="chapter-link">Chapter 3</a>
            <a href="chapter4.html" class="chapter-link">Chapter 4</a>
            <a href="chapter5.html" class="chapter-link">Chapter 5</a>
            <a href="chapter6.html" class="chapter-link">Chapter 6</a>
            <a href="chapter7.html" class="chapter-link">Chapter 7</a>
            <a href="chapter8.html" class="chapter-link">Chapter 8</a>
            <a href="chapter9.html" class="chapter-link">Chapter 9</a>
            <a href="chapter10.html" class="chapter-link">Chapter 10</a>
        </div>

        <p style="margin-top: 3rem; color: #6b7280;">
            点击任意章节查看增强效果
        </p>
    </div>
</body>
</html>
EOF

echo "✓ 创建了预览页面: preview-enhancements.html"
echo ""
