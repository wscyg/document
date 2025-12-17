#!/usr/bin/env python3
import re
import os
from pathlib import Path

def extract_content_from_html(html_file):
    """从HTML文件中提取主要文本内容"""
    try:
        with open(html_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 提取标题
        title_match = re.search(r'<title>([^<]+)</title>', content)
        title = title_match.group(1) if title_match else "Unknown"
        
        # 删除script和style标签
        content = re.sub(r'<script[^>]*>.*?</script>', '', content, flags=re.DOTALL)
        content = re.sub(r'<style[^>]*>.*?</style>', '', content, flags=re.DOTALL)
        
        # 获取body内容
        body_match = re.search(r'<body[^>]*>(.*)</body>', content, re.DOTALL)
        if not body_match:
            body_match = re.search(r'<main[^>]*>(.*)</main>', content, re.DOTALL)
        
        body_content = body_match.group(1) if body_match else content
        
        # 删除所有HTML标签
        text_content = re.sub(r'<[^>]+>', '\n', body_content)
        
        # 清理文本
        lines = [line.strip() for line in text_content.split('\n') if line.strip()]
        text = '\n'.join(lines)
        
        # 去除重复空行
        text = re.sub(r'\n{3,}', '\n\n', text)
        
        return title, text[:2000]  # 返回标题和前2000字符
        
    except Exception as e:
        return f"Error: {e}", ""

# 处理所有chapter文件
chapters = sorted([f for f in os.listdir('.') if f.startswith('chapter') and f.endswith('.html')])
for ch_file in chapters[:5]:  # 先处理前5个
    title, content = extract_content_from_html(ch_file)
    print(f"\n{'='*70}")
    print(f"FILE: {ch_file}")
    print(f"TITLE: {title}")
    print(f"{'='*70}")
    print(content[:1500])
    print("\n")

