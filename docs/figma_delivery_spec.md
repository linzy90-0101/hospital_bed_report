Figma Delivery Specification

1) Page Layout (Frames)
- Desktop: Header (full-width), Main area with a left Chart area (70%) and right Sidebar (30%) for meta, lists, and controls. Footer for version/copyright.
- Tablet / Mobile: single-column stack; Sidebar becomes collapsible panel or bottom drawer.
- Frames: Dashboard, Beds, Metrics, Admin (each with Desktop/Tablet/Mobile variants).

2) Color Palette (Tokens)
- color.primary: #0B66FF
- color.primary-600 / -400 / -200: use tonal variants for states
- color.surface: #FFFFFF
- color.page-bg: #F6F8FA
- color.text.primary: #111827
- color.text.muted: #6B7280
- color.success: #16A34A
- color.warning: #F59E0B
- color.danger: #EF4444
- Define Color Styles in Figma with names like color.primary, color.surface, color.text.primary.

3) Typography & Spacing (Tokens)
- Font family: Inter (with Noto Sans SC fallback)
- Sizes: h1:28px, h2:20px, body:14px, caption:12px
- Spacing scale (8px baseline): space-1=4px, space-2=8px, space-3=16px, space-4=24px, space-5=32px
- Grid: 12-column layout for desktop, 8px spacing system

4) Component Library
- Header (logo + nav + user menu)
- Filters bar (date range, hospital/department selects)
- Chart container (ECharts) with loading/empty states
- SideCard (meta, latest events, export button)
- DataTable (paginated, sortable, selectable rows)
- Modal / Drawer (details, upload)
- Toasts / Alerts, Skeleton loaders, Pagination, DatePicker
- Icon set: SVG icons exported separately

5) Responsive Breakpoints
- Mobile: <=600px
- Tablet: 601–899px
- Desktop: >=900px

6) Export Tokens & Deliverables
- Exportable tokens: colors, typography, spacing (JSON), CSS variables (css-vars.css), ECharts theme (echarts-theme.json)
- Components: Figma components + variants
- Assets: icons/*.svg, exportable PNGs for documentation
- Naming: token.camelCase (e.g., color.primary, font.size.h2, space.3)

7) Accessibility & Guidelines
- Text contrast >= 4.5:1 for body text
- Interactive target size >= 44x44 px
- Keyboard focus states defined for interactive components

8) Figma Deliverables Checklist (to provide)
- Frames for Desktop/Tablet/Mobile with prototype flows
- Components page (all components + variants)
- Tokens page (colors, typography, spacing)
- Icons page (SVG vectors)
- Export package: design-tokens.json, css-vars.css, echarts-theme.json, icons.zip

Notes
- Provide a single Figma file or a share link; label pages and components clearly. Export tokens as JSON for developer consumption.

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>
