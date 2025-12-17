# SVG 模板与风格约定

- 统一字体：`sans-serif`；字号 10–14；线条宽度 1–2。
- 颜色规范：主题蓝 `#4F81BD`、强调橙 `#F39C12`、辅助灰 `#95A5A6`、成功绿 `#2ECC71`、危险红 `#E74C3C`。
- 可访问性：每张图包含 `<title>` 与 `<desc>`，节点有语义标签。
- 画布尺寸：默认 960×540（16:9），坐标从左上角 (0,0) 开始。
- 元素命名：`node-*`、`edge-*`、`group-*`，便于检索。

示例片段：

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="960" height="540" viewBox="0 0 960 540">
  <title>示意图标题</title>
  <desc>一句话描述该图表达的核心信息。</desc>
  <rect x="20" y="20" width="200" height="60" rx="8" fill="#4F81BD" fill-opacity="0.15" stroke="#4F81BD"/>
  <text x="30" y="55" font-family="sans-serif" font-size="14" fill="#2C3E50">节点</text>
  <line x1="220" y1="50" x2="350" y2="50" stroke="#7F8C8D" marker-end="url(#arrow)"/>
  <defs>
    <marker id="arrow" orient="auto" markerWidth="6" markerHeight="6" refX="5" refY="3">
      <path d="M0,0 L6,3 L0,6 Z" fill="#7F8C8D"/>
    </marker>
  </defs>
  <!-- 更多元素... -->
  </svg>
```

## 深度解析页（Transformer 掩码）配色规范

为确保与“Transformer 掩码机制与架构深度解析”页面一致，请在相关 SVG 中使用如下语义配色：

- 编码器：`#22c55e`（绿色）
- 解码器：`#3b82f6`（蓝色）
- 掩码自注意力：`#ec4899`（粉）
- 交叉注意力：`#8b5cf6`（紫）
- 错误/警告：`#ef4444`（红）
- 注意/提示：`#fbbf24`（黄）

并在图中统一：
- 标注矩阵维度 `[rows, cols]` 与关键中间变量；
- 用箭头标清主数据流与残差流；
- 提供 `<title>` 与 `<desc>` 元数据。
