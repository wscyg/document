/**
 * 大模型推理优化教程 - SVG图表生成库
 * Agent 3 可视化优化 - 专业SVG图表工具
 *
 * 功能：
 * - 性能对比图表
 * - 架构流程图
 * - 数据可视化
 * - 动画效果
 */

// 颜色配置
const SVGColors = {
  primary: '#00e5ff',      // 青色 - 速度
  secondary: '#d946ef',    // 紫色 - 优化
  success: '#22c55e',      // 绿色 - 提升
  danger: '#ef4444',       // 红色 - 问题
  warning: '#f59e0b',      // 橙色 - 警告
  bg: '#1e2139',
  text: '#ffffff',
  textMuted: '#a0aec0'
};

/**
 * SVG基础工具类
 */
class SVGBuilder {
  constructor(width = 1000, height = 400) {
    this.width = width;
    this.height = height;
    this.elements = [];
    this.defs = [];
    this.animations = [];
  }

  // 添加渐变定义
  addGradient(id, color1, color2, direction = 'vertical') {
    const gradient = direction === 'vertical'
      ? `<linearGradient id="${id}" x1="0%" y1="0%" x2="0%" y2="100%">`
      : `<linearGradient id="${id}" x1="0%" y1="0%" x2="100%" y2="0%">`;

    this.defs.push(`
      ${gradient}
        <stop offset="0%" style="stop-color:${color1};stop-opacity:1"/>
        <stop offset="100%" style="stop-color:${color2};stop-opacity:1"/>
      </linearGradient>
    `);
    return this;
  }

  // 添加阴影滤镜
  addShadow(id, blur = 5, opacity = 0.3) {
    this.defs.push(`
      <filter id="${id}">
        <feGaussianBlur in="SourceAlpha" stdDeviation="${blur}"/>
        <feOffset dx="0" dy="2" result="offsetblur"/>
        <feComponentTransfer>
          <feFuncA type="linear" slope="${opacity}"/>
        </feComponentTransfer>
        <feMerge>
          <feMergeNode/>
          <feMergeNode in="SourceGraphic"/>
        </feMerge>
      </filter>
    `);
    return this;
  }

  // 添加发光效果
  addGlow(id, color, blur = 10) {
    this.defs.push(`
      <filter id="${id}">
        <feGaussianBlur stdDeviation="${blur}" result="coloredBlur"/>
        <feMerge>
          <feMergeNode in="coloredBlur"/>
          <feMergeNode in="SourceGraphic"/>
        </feMerge>
      </filter>
    `);
    return this;
  }

  // 矩形
  rect(x, y, width, height, options = {}) {
    const {
      fill = SVGColors.primary,
      stroke = 'none',
      strokeWidth = 2,
      rx = 0,
      opacity = 1,
      filter = '',
      animate = null
    } = options;

    let element = `<rect x="${x}" y="${y}" width="${width}" height="${height}" fill="${fill}" stroke="${stroke}" stroke-width="${strokeWidth}" rx="${rx}" opacity="${opacity}" ${filter ? `filter="url(#${filter})"` : ''}`;

    if (animate) {
      element += `>\n${this.createAnimation(animate)}\n</rect>`;
    } else {
      element += '/>';
    }

    this.elements.push(element);
    return this;
  }

  // 圆形
  circle(cx, cy, r, options = {}) {
    const {
      fill = SVGColors.primary,
      stroke = 'none',
      strokeWidth = 2,
      opacity = 1,
      filter = ''
    } = options;

    this.elements.push(`<circle cx="${cx}" cy="${cy}" r="${r}" fill="${fill}" stroke="${stroke}" stroke-width="${strokeWidth}" opacity="${opacity}" ${filter ? `filter="url(#${filter})"` : ''}/>`);
    return this;
  }

  // 线条
  line(x1, y1, x2, y2, options = {}) {
    const {
      stroke = SVGColors.primary,
      strokeWidth = 2,
      dasharray = '',
      marker = ''
    } = options;

    this.elements.push(`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${stroke}" stroke-width="${strokeWidth}" ${dasharray ? `stroke-dasharray="${dasharray}"` : ''} ${marker ? `marker-end="url(#${marker})"` : ''}/>`);
    return this;
  }

  // 路径
  path(d, options = {}) {
    const {
      fill = 'none',
      stroke = SVGColors.primary,
      strokeWidth = 2,
      opacity = 1
    } = options;

    this.elements.push(`<path d="${d}" fill="${fill}" stroke="${stroke}" stroke-width="${strokeWidth}" opacity="${opacity}"/>`);
    return this;
  }

  // 文本
  text(x, y, content, options = {}) {
    const {
      fill = SVGColors.text,
      fontSize = 14,
      fontWeight = 'normal',
      textAnchor = 'start',
      opacity = 1
    } = options;

    this.elements.push(`<text x="${x}" y="${y}" fill="${fill}" font-size="${fontSize}" font-weight="${fontWeight}" text-anchor="${textAnchor}" opacity="${opacity}">${content}</text>`);
    return this;
  }

  // 多边形
  polygon(points, options = {}) {
    const {
      fill = SVGColors.primary,
      stroke = 'none',
      strokeWidth = 2,
      opacity = 1
    } = options;

    const pointsStr = points.map(p => `${p.x},${p.y}`).join(' ');
    this.elements.push(`<polygon points="${pointsStr}" fill="${fill}" stroke="${stroke}" stroke-width="${strokeWidth}" opacity="${opacity}"/>`);
    return this;
  }

  // 箭头标记
  addArrowMarker(id, color = SVGColors.primary) {
    this.defs.push(`
      <marker id="${id}" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto" markerUnits="strokeWidth">
        <path d="M0,0 L0,6 L9,3 z" fill="${color}"/>
      </marker>
    `);
    return this;
  }

  // 创建动画
  createAnimation(config) {
    const {
      type = 'opacity',
      from = 0,
      to = 1,
      dur = '1s',
      begin = '0s',
      repeatCount = 'indefinite'
    } = config;

    return `<animate attributeName="${type}" from="${from}" to="${to}" dur="${dur}" begin="${begin}" repeatCount="${repeatCount}"/>`;
  }

  // 生成SVG
  build() {
    const defsContent = this.defs.length > 0 ? `<defs>${this.defs.join('\n')}</defs>` : '';
    return `
      <svg viewBox="0 0 ${this.width} ${this.height}" xmlns="http://www.w3.org/2000/svg" class="w-full">
        ${defsContent}
        ${this.elements.join('\n')}
      </svg>
    `;
  }
}

/**
 * 性能对比柱状图
 */
function createPerformanceChart(data, options = {}) {
  const {
    width = 1000,
    height = 400,
    title = '性能对比',
    showAnimation = true
  } = options;

  const svg = new SVGBuilder(width, height);

  // 添加渐变
  svg.addGradient('perfGradient1', SVGColors.danger, '#8b0000');
  svg.addGradient('perfGradient2', SVGColors.success, '#065f46');
  svg.addShadow('shadow1');

  // 标题
  svg.text(width / 2, 40, title, {
    fontSize: 24,
    fontWeight: 'bold',
    textAnchor: 'middle',
    fill: SVGColors.primary
  });

  // 绘制坐标轴
  const margin = { top: 80, right: 50, bottom: 80, left: 80 };
  const chartWidth = width - margin.left - margin.right;
  const chartHeight = height - margin.top - margin.bottom;

  // Y轴
  svg.line(margin.left, margin.top, margin.left, height - margin.bottom, {
    stroke: SVGColors.textMuted,
    strokeWidth: 2
  });

  // X轴
  svg.line(margin.left, height - margin.bottom, width - margin.right, height - margin.bottom, {
    stroke: SVGColors.textMuted,
    strokeWidth: 2
  });

  // 找出最大值用于缩放
  const maxValue = Math.max(...data.map(d => d.value));
  const scale = chartHeight / maxValue;

  // 绘制柱状图
  const barWidth = chartWidth / data.length * 0.6;
  const gap = chartWidth / data.length * 0.4;

  data.forEach((item, index) => {
    const x = margin.left + index * (barWidth + gap) + gap / 2;
    const barHeight = item.value * scale;
    const y = height - margin.bottom - barHeight;

    // 柱子
    const gradient = item.improved ? 'perfGradient2' : 'perfGradient1';
    svg.rect(x, y, barWidth, barHeight, {
      fill: `url(#${gradient})`,
      rx: 5,
      filter: 'shadow1',
      animate: showAnimation ? {
        type: 'height',
        from: 0,
        to: barHeight,
        dur: '1s',
        begin: `${index * 0.1}s`,
        repeatCount: '1'
      } : null
    });

    // 标签
    svg.text(x + barWidth / 2, height - margin.bottom + 25, item.label, {
      fontSize: 12,
      textAnchor: 'middle',
      fill: SVGColors.text
    });

    // 数值
    svg.text(x + barWidth / 2, y - 10, item.value.toFixed(1) + (item.unit || ''), {
      fontSize: 14,
      fontWeight: 'bold',
      textAnchor: 'middle',
      fill: item.improved ? SVGColors.success : SVGColors.danger
    });
  });

  // Y轴标签
  svg.text(margin.left - 15, margin.top - 20, '性能指标', {
    fontSize: 12,
    textAnchor: 'end',
    fill: SVGColors.textMuted
  });

  return svg.build();
}

/**
 * 架构流程图
 */
function createFlowDiagram(nodes, connections, options = {}) {
  const {
    width = 1000,
    height = 400,
    title = '系统架构'
  } = options;

  const svg = new SVGBuilder(width, height);

  // 添加样式
  svg.addGradient('nodeGradient', SVGColors.primary, SVGColors.secondary);
  svg.addShadow('nodeShadow', 3);
  svg.addArrowMarker('arrow', SVGColors.primary);

  // 标题
  svg.text(width / 2, 40, title, {
    fontSize: 24,
    fontWeight: 'bold',
    textAnchor: 'middle',
    fill: SVGColors.primary
  });

  // 绘制连接线
  connections.forEach(conn => {
    const from = nodes.find(n => n.id === conn.from);
    const to = nodes.find(n => n.id === conn.to);

    if (from && to) {
      svg.line(
        from.x + from.width,
        from.y + from.height / 2,
        to.x,
        to.y + to.height / 2,
        {
          stroke: SVGColors.primary,
          strokeWidth: 2,
          marker: 'arrow'
        }
      );

      // 连接线标签
      if (conn.label) {
        const midX = (from.x + from.width + to.x) / 2;
        const midY = (from.y + to.y + from.height + to.height) / 4;
        svg.text(midX, midY - 5, conn.label, {
          fontSize: 11,
          textAnchor: 'middle',
          fill: SVGColors.textMuted
        });
      }
    }
  });

  // 绘制节点
  nodes.forEach(node => {
    // 节点框
    svg.rect(node.x, node.y, node.width, node.height, {
      fill: node.color || 'url(#nodeGradient)',
      rx: 10,
      filter: 'nodeShadow'
    });

    // 节点文本
    svg.text(
      node.x + node.width / 2,
      node.y + node.height / 2 + 5,
      node.label,
      {
        fontSize: 14,
        fontWeight: 'bold',
        textAnchor: 'middle',
        fill: SVGColors.text
      }
    );

    // 节点图标
    if (node.icon) {
      svg.text(
        node.x + node.width / 2,
        node.y + node.height / 2 - 15,
        node.icon,
        {
          fontSize: 20,
          textAnchor: 'middle'
        }
      );
    }
  });

  return svg.build();
}

/**
 * 时间线图
 */
function createTimeline(events, options = {}) {
  const {
    width = 1000,
    height = 400,
    title = '技术演进时间线'
  } = options;

  const svg = new SVGBuilder(width, height);

  // 添加样式
  svg.addGradient('timelineGradient', SVGColors.primary, SVGColors.secondary, 'horizontal');
  svg.addGlow('eventGlow', SVGColors.primary);

  // 标题
  svg.text(width / 2, 40, title, {
    fontSize: 24,
    fontWeight: 'bold',
    textAnchor: 'middle',
    fill: SVGColors.primary
  });

  // 时间轴主线
  const lineY = height / 2;
  const startX = 100;
  const endX = width - 100;

  svg.line(startX, lineY, endX, lineY, {
    stroke: 'url(#timelineGradient)',
    strokeWidth: 4
  });

  // 箭头
  svg.addArrowMarker('timeArrow', SVGColors.secondary);
  svg.line(endX - 20, lineY, endX, lineY, {
    stroke: SVGColors.secondary,
    strokeWidth: 4,
    marker: 'timeArrow'
  });

  // 事件节点
  const eventSpacing = (endX - startX) / (events.length + 1);

  events.forEach((event, index) => {
    const x = startX + (index + 1) * eventSpacing;
    const isTop = index % 2 === 0;
    const eventY = isTop ? lineY - 80 : lineY + 80;

    // 连接线
    svg.line(x, lineY, x, eventY + (isTop ? 30 : -30), {
      stroke: SVGColors.primary,
      strokeWidth: 2,
      dasharray: '5,5'
    });

    // 事件节点圆圈
    svg.circle(x, lineY, 8, {
      fill: SVGColors.primary,
      filter: 'eventGlow'
    });

    // 事件框
    const boxWidth = 150;
    const boxHeight = 60;
    svg.rect(x - boxWidth / 2, eventY - (isTop ? boxHeight : 0), boxWidth, boxHeight, {
      fill: SVGColors.bg,
      stroke: SVGColors.primary,
      strokeWidth: 2,
      rx: 8
    });

    // 事件标题
    svg.text(x, eventY + (isTop ? -boxHeight + 20 : 20), event.title, {
      fontSize: 13,
      fontWeight: 'bold',
      textAnchor: 'middle',
      fill: SVGColors.primary
    });

    // 事件日期
    svg.text(x, eventY + (isTop ? -boxHeight + 40 : 40), event.date, {
      fontSize: 11,
      textAnchor: 'middle',
      fill: SVGColors.textMuted
    });
  });

  return svg.build();
}

/**
 * 内存占用可视化
 */
function createMemoryVisualization(segments, options = {}) {
  const {
    width = 1000,
    height = 200,
    title = '内存占用分析',
    total = 100
  } = options;

  const svg = new SVGBuilder(width, height);

  // 标题
  svg.text(width / 2, 30, title, {
    fontSize: 20,
    fontWeight: 'bold',
    textAnchor: 'middle',
    fill: SVGColors.primary
  });

  // 内存条
  const barHeight = 60;
  const barY = 70;
  const startX = 50;
  const barWidth = width - 100;

  let currentX = startX;

  segments.forEach((segment, index) => {
    const segmentWidth = (segment.value / total) * barWidth;

    // 渐变
    const gradId = `memGrad${index}`;
    svg.addGradient(gradId, segment.color, segment.color + '80');

    // 分段
    svg.rect(currentX, barY, segmentWidth, barHeight, {
      fill: `url(#${gradId})`,
      stroke: SVGColors.text,
      strokeWidth: 1,
      opacity: 0.8
    });

    // 标签
    if (segmentWidth > 80) {
      svg.text(currentX + segmentWidth / 2, barY + barHeight / 2 + 5, segment.label, {
        fontSize: 12,
        fontWeight: 'bold',
        textAnchor: 'middle',
        fill: SVGColors.text
      });

      svg.text(currentX + segmentWidth / 2, barY + barHeight + 20, `${segment.value}${segment.unit || 'GB'}`, {
        fontSize: 11,
        textAnchor: 'middle',
        fill: SVGColors.textMuted
      });
    }

    currentX += segmentWidth;
  });

  // 总容量标签
  svg.text(width / 2, barY + barHeight + 50, `总计: ${total}GB`, {
    fontSize: 14,
    fontWeight: 'bold',
    textAnchor: 'middle',
    fill: SVGColors.primary
  });

  return svg.build();
}

/**
 * 折线图 - 性能趋势
 */
function createLineChart(data, options = {}) {
  const {
    width = 1000,
    height = 400,
    title = '性能趋势',
    xLabel = 'Time',
    yLabel = 'Performance'
  } = options;

  const svg = new SVGBuilder(width, height);

  // 样式
  svg.addGradient('lineGradient', SVGColors.primary, SVGColors.secondary);
  svg.addShadow('lineShadow');
  svg.addGlow('pointGlow', SVGColors.primary);

  // 标题
  svg.text(width / 2, 40, title, {
    fontSize: 24,
    fontWeight: 'bold',
    textAnchor: 'middle',
    fill: SVGColors.primary
  });

  // 边距
  const margin = { top: 80, right: 50, bottom: 80, left: 80 };
  const chartWidth = width - margin.left - margin.right;
  const chartHeight = height - margin.top - margin.bottom;

  // 坐标轴
  svg.line(margin.left, margin.top, margin.left, height - margin.bottom, {
    stroke: SVGColors.textMuted,
    strokeWidth: 2
  });

  svg.line(margin.left, height - margin.bottom, width - margin.right, height - margin.bottom, {
    stroke: SVGColors.textMuted,
    strokeWidth: 2
  });

  // 轴标签
  svg.text(width / 2, height - 20, xLabel, {
    fontSize: 14,
    textAnchor: 'middle',
    fill: SVGColors.textMuted
  });

  svg.text(30, margin.top - 20, yLabel, {
    fontSize: 14,
    textAnchor: 'middle',
    fill: SVGColors.textMuted
  });

  // 数据缩放
  const maxY = Math.max(...data.map(d => d.value));
  const scaleX = chartWidth / (data.length - 1);
  const scaleY = chartHeight / maxY;

  // 创建路径
  const points = data.map((d, i) => ({
    x: margin.left + i * scaleX,
    y: height - margin.bottom - d.value * scaleY
  }));

  // 绘制面积
  const areaPath = `M ${margin.left},${height - margin.bottom} L ${points.map(p => `${p.x},${p.y}`).join(' L ')} L ${points[points.length - 1].x},${height - margin.bottom} Z`;
  svg.path(areaPath, {
    fill: SVGColors.primary,
    opacity: 0.2
  });

  // 绘制线条
  const linePath = `M ${points.map(p => `${p.x},${p.y}`).join(' L ')}`;
  svg.path(linePath, {
    stroke: SVGColors.primary,
    strokeWidth: 3,
    filter: 'lineShadow'
  });

  // 数据点
  points.forEach((point, index) => {
    svg.circle(point.x, point.y, 5, {
      fill: SVGColors.primary,
      filter: 'pointGlow'
    });

    // 标签
    if (data[index].label) {
      svg.text(point.x, height - margin.bottom + 25, data[index].label, {
        fontSize: 11,
        textAnchor: 'middle',
        fill: SVGColors.textMuted
      });
    }
  });

  return svg.build();
}

// 导出所有函数
if (typeof module !== 'undefined' && module.exports) {
  module.exports = {
    SVGBuilder,
    SVGColors,
    createPerformanceChart,
    createFlowDiagram,
    createTimeline,
    createMemoryVisualization,
    createLineChart
  };
}
