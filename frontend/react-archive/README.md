准备与安装说明

目标：在 `frontend/` 下快速搭建一个 React + Vite + Tailwind 的开发环境，并准备好要用到的 UI 库和工具。

建议安装（在 `frontend/` 目录运行）：

1) 初始化并安装依赖：

```bash
npm install
# 或者使用 pnpm / yarn
# pnpm install
# yarn
```

2) 若尚未初始化 node 模块（第一次）：

```bash
cd frontend
npm install
```

3) 安装额外建议（如果需要）：

```bash
# shadcn/ui 通常需要手动按其文档引导（Radix + Tailwind），参见: https://ui.shadcn.com/
# 安装常用图表/状态/查询库
npm install @tanstack/react-query swr @tanstack/react-table zustand recharts echarts lucide-react framer-motion next-themes
```

4) 启动开发服务器：

```bash
npm run dev
```

说明文件：
- `index.html`：Vite 入口
- `src/main.jsx` / `src/App.jsx`：示例入口与组件
- `tailwind.config.cjs` / `postcss.config.cjs` / `src/index.css`：Tailwind 配置与样式入口

下步：运行 `npm install` 安装依赖并启动 `npm run dev` 来验证。