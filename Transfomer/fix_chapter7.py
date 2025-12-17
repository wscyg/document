#!/usr/bin/env python3
"""
Fix chapter7.html - add missing shared-interactions.js
"""
from pathlib import Path

chapter7_path = Path('/Users/wangshi05/WebstormProjects/正则化/Transfomer/chapter7.html')

with open(chapter7_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Check if the script is missing
if 'shared-interactions.js' not in content:
    print("⚠️  shared-interactions.js missing from chapter7.html")

    # Check if there's a </body> tag
    if '</body>' in content:
        # Add the script before </body>
        script_addition = '''
    <!-- 🎯 Shared Interactions -->
    <script src="shared/shared-interactions.js"></script>
'''
        content = content.replace('</body>', script_addition + '</body>')
        print("✓ Added shared-interactions.js before </body>")
    else:
        # No </body> tag found, add both script and closing tags
        script_addition = '''

    <!-- 🎯 Shared Interactions -->
    <script src="shared/shared-interactions.js"></script>
</body>
</html>'''
        content += script_addition
        print("✓ Added shared-interactions.js and closing tags")

    # Write back
    with open(chapter7_path, 'w', encoding='utf-8') as f:
        f.write(content)

    print("✅ chapter7.html fixed!")
else:
    print("✅ chapter7.html already has shared-interactions.js")
