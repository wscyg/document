# 深度学习课程 - 统一视觉系统使用指南

## 📚 快速开始

### 基础示例

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <link rel="stylesheet" href="shared/shared-visual-system.css">
</head>
<body>
    <div id="note-container"></div>
    
    <script src="shared/sticky-notes.js"></script>
    <script>
        // 创建便签
        const note = new StickyNoteGenerator({
            containerId: 'note-container',
            text: 'Hello World!',
            color: 'yellow'
        });
    </script>
</body>
</html>
```

完整文档请查看README.md
