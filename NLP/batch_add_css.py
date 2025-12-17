#!/usr/bin/env python3
"""
批量为NLP章节添加增强CSS样式
自动在每个章节的</style>标签前插入增强样式
"""

import os
import re

# 增强CSS样式
ENHANCED_CSS = """
        /* ===== 增强：思考时刻卡片 ===== */
        .think-moment {
            background: linear-gradient(135deg, rgba(139, 92, 246, 0.15), rgba(124, 58, 237, 0.1));
            border-radius: 1rem;
            padding: 2rem;
            margin: 2rem 0;
            border-left: 4px solid var(--accent, #8b5cf6);
            position: relative;
        }

        .think-moment::before {
            content: '🤔';
            position: absolute;
            top: -15px;
            left: 20px;
            font-size: 2rem;
            background: var(--bg-section, #1e293b);
            padding: 0 0.5rem;
            border-radius: 50%;
        }

        .think-moment h4 {
            color: var(--accent, #8b5cf6);
            margin-bottom: 1rem;
            font-size: 1.2rem;
        }

        .think-moment .reveal-answer {
            margin-top: 1rem;
            padding: 1rem;
            background: rgba(0, 0, 0, 0.2);
            border-radius: 0.5rem;
            display: none;
        }

        .think-moment .reveal-answer.show {
            display: block;
            animation: fadeIn 0.5s ease;
        }

        .think-moment .reveal-btn {
            background: var(--accent, #8b5cf6);
            color: white;
            border: none;
            padding: 0.5rem 1rem;
            border-radius: 0.5rem;
            cursor: pointer;
            margin-top: 1rem;
            transition: all 0.3s ease;
        }

        .think-moment .reveal-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(139, 92, 246, 0.4);
        }

        /* ===== 增强：专家思维对比框 ===== */
        .expert-compare {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1.5rem;
            margin: 2rem 0;
        }

        @media (max-width: 768px) {
            .expert-compare {
                grid-template-columns: 1fr;
            }
        }

        .novice-box, .expert-box {
            padding: 1.5rem;
            border-radius: 1rem;
            position: relative;
        }

        .novice-box {
            background: linear-gradient(135deg, rgba(239, 68, 68, 0.1), rgba(220, 38, 38, 0.05));
            border: 2px solid rgba(239, 68, 68, 0.3);
        }

        .novice-box::before {
            content: '❌ 新手思维';
            position: absolute;
            top: -12px;
            left: 15px;
            background: var(--bg-section, #1e293b);
            padding: 0 0.5rem;
            color: #ef4444;
            font-weight: bold;
            font-size: 0.9rem;
        }

        .expert-box {
            background: linear-gradient(135deg, rgba(34, 197, 94, 0.1), rgba(22, 163, 74, 0.05));
            border: 2px solid rgba(34, 197, 94, 0.3);
        }

        .expert-box::before {
            content: '✅ 专家思维';
            position: absolute;
            top: -12px;
            left: 15px;
            background: var(--bg-section, #1e293b);
            padding: 0 0.5rem;
            color: #22c55e;
            font-weight: bold;
            font-size: 0.9rem;
        }

        /* ===== 增强：认知冲突框 ===== */
        .cognitive-conflict {
            background: linear-gradient(135deg, rgba(251, 191, 36, 0.15), rgba(245, 158, 11, 0.1));
            border: 2px dashed #fbbf24;
            border-radius: 1rem;
            padding: 2rem;
            margin: 2rem 0;
            text-align: center;
        }

        .cognitive-conflict h4 {
            color: #fbbf24;
            font-size: 1.3rem;
            margin-bottom: 1rem;
        }

        .cognitive-conflict .surprise {
            font-size: 3rem;
            margin: 1rem 0;
        }

        /* ===== 增强：互动SVG hover效果 ===== */
        .interactive-svg {
            cursor: pointer;
            transition: all 0.3s ease;
        }

        .interactive-svg:hover {
            transform: scale(1.02);
            filter: drop-shadow(0 10px 20px rgba(99, 102, 241, 0.3));
        }

        /* ===== 增强：故事连接器 ===== */
        .story-connector {
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 2rem 0;
            color: var(--text-muted, #94a3b8);
        }

        .story-connector::before,
        .story-connector::after {
            content: '';
            flex: 1;
            height: 1px;
            background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
        }

        .story-connector span {
            padding: 0 1.5rem;
            font-style: italic;
            font-size: 0.95rem;
        }

        /* ===== 增强：代码沙箱提示 ===== */
        .sandbox-hint {
            background: linear-gradient(135deg, rgba(6, 182, 212, 0.1), rgba(14, 165, 233, 0.05));
            border: 1px solid rgba(6, 182, 212, 0.3);
            border-radius: 0.75rem;
            padding: 1rem 1.5rem;
            margin: 1rem 0;
            display: flex;
            align-items: center;
            gap: 1rem;
        }

        .sandbox-hint .icon {
            font-size: 1.5rem;
        }

        .sandbox-hint .text {
            flex: 1;
        }

        .sandbox-hint .text strong {
            color: #06b6d4;
        }

        /* ===== 增强：进度追踪徽章 ===== */
        .progress-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.2), rgba(139, 92, 246, 0.1));
            padding: 0.5rem 1rem;
            border-radius: 2rem;
            font-size: 0.85rem;
            color: #8b5cf6;
            margin-bottom: 1rem;
        }

        /* ===== 动画 ===== */
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        @keyframes pulse-glow {
            0%, 100% { box-shadow: 0 0 5px rgba(99, 102, 241, 0.5); }
            50% { box-shadow: 0 0 20px rgba(99, 102, 241, 0.8); }
        }

        .highlight-pulse {
            animation: pulse-glow 2s infinite;
        }
"""

# 要处理的文件列表
FILES = [
    'chapter2.html',
    'chapter3.html',
    'chapter4.html',
    'chapter5.html',
    'chapter6.html',
    'chapter7.html',
    'chapter8.html',
    'chapter9.html'
]

def add_enhanced_css(filepath):
    """在文件的</style>标签前添加增强CSS"""
    try:
        # 读取文件
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # 检查是否已经添加过
        if 'think-moment' in content:
            print(f"✓ {filepath} 已经包含增强CSS，跳过")
            return False

        # 在</style>前插入增强CSS
        if '</style>' in content:
            content = content.replace('    </style>', ENHANCED_CSS + '    </style>')

            # 写回文件
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)

            print(f"✓ {filepath} 增强CSS添加成功")
            return True
        else:
            print(f"✗ {filepath} 未找到</style>标签")
            return False

    except Exception as e:
        print(f"✗ {filepath} 处理失败: {e}")
        return False

def main():
    """主函数"""
    print("=" * 60)
    print("NLP章节批量CSS增强工具")
    print("=" * 60)

    success_count = 0
    skip_count = 0
    fail_count = 0

    for filename in FILES:
        filepath = os.path.join('/Users/wangshi05/WebstormProjects/正则化/NLP', filename)

        if not os.path.exists(filepath):
            print(f"✗ {filename} 文件不存在")
            fail_count += 1
            continue

        result = add_enhanced_css(filepath)
        if result:
            success_count += 1
        elif result is False and 'think-moment' in open(filepath, 'r', encoding='utf-8').read():
            skip_count += 1
        else:
            fail_count += 1

    print("=" * 60)
    print(f"处理完成: 成功 {success_count} | 跳过 {skip_count} | 失败 {fail_count}")
    print("=" * 60)

    if success_count > 0:
        print("\n✨ 增强CSS已成功添加到以下功能：")
        print("  • 思考时刻卡片 (.think-moment)")
        print("  • 专家思维对比 (.expert-compare)")
        print("  • 认知冲突框 (.cognitive-conflict)")
        print("  • 代码沙箱提示 (.sandbox-hint)")
        print("  • 故事连接器 (.story-connector)")
        print("  • 交互SVG增强 (.interactive-svg)")
        print("\n📖 下一步: 根据各章节内容添加具体的互动元素")
        print("   参考文档: apply_enhancements.md")

if __name__ == '__main__':
    main()
