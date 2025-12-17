#!/usr/bin/env python3
import re
import os
import json

def extract_title_and_key_points(html_file):
    """从HTML文件中提取标题和关键信息"""
    try:
        with open(html_file, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        # 提取标题
        title_match = re.search(r'<title>([^<]+)</title>', content)
        title = title_match.group(1) if title_match else "Unknown"
        
        # 删除script和style标签以获取纯文本
        content = re.sub(r'<script[^>]*>.*?</script>', '', content, flags=re.DOTALL)
        content = re.sub(r'<style[^>]*>.*?</style>', '', content, flags=re.DOTALL)
        
        # 删除HTML标签
        text = re.sub(r'<[^>]+>', '\n', content)
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        text = '\n'.join(lines)
        
        return {
            'title': title,
            'content_preview': text[:3000],
            'file': html_file
        }
        
    except Exception as e:
        return {'title': f"Error: {e}", 'content_preview': "", 'file': html_file}

# 获取所有chapter文件
chapters = sorted([f for f in os.listdir('.') if f.startswith('chapter') and f.endswith('.html')])

# 提取信息
chapter_data = {}
for ch_file in chapters:
    data = extract_title_and_key_points(ch_file)
    chapter_data[ch_file] = data
    
# 输出JSON供后续处理
print(json.dumps(chapter_data, ensure_ascii=False, indent=2))

