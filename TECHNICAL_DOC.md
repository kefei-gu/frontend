# Technical Documentation — AI-Optimised Hydroponic Analytics Platform

## 1. Project Overview

This project is an **AI-Optimised Hydroponic Analytics Platform** built on top of the open-source [Vue Vben Admin](https://github.com/vbenjs/vue-vben-admin) (v5.7.0) framework. The platform provides an interactive dashboard for monitoring hydroponic growing environments, simulating plant growth under various conditions, comparing baseline vs AI-optimised scenarios, and reviewing historical environment data.

## 2. Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Frontend Framework | **Vue 3** (Composition API + `<script setup>`) | Reactive UI components |
| Build Tool | **Vite** | Fast dev server & production bundling |
| Language | **TypeScript** | Type-safe development |
| UI Library | **Ant Design Vue** | Pre-built UI components (Cards, Tables, Sliders, etc.) |
| Charting | **Apache ECharts** (via `@vben/plugins/echarts`) | Line charts, gauge charts, bar charts |
| State Management | **Pinia** | Centralised application state |
| Routing | **Vue Router** | Client-side navigation & route guards |
| Internationalisation | **vue-i18n** (via `@vben/locales`) | Multi-language support (en-US, zh-CN) |
| Form Validation | **Zod** | Schema-based validation on auth forms |
| Mock Backend | **Nitro** (port 5320) | File-based API mock server |
| Future Backend | **FastAPI** + **PyJWT** + **Pydantic** | Python REST API (prepared, not yet deployed) |
| Package Manager | **pnpm** (workspace mode) | Monorepo dependency management |
| Task Runner | **Turborepo** | Parallel build orchestration |
| Code Quality | **ESLint**, **Stylelint**, **Oxlint** | Linting & formatting |

## 3. Base Framework: Vue Vben Admin

Vue Vben Admin is a production-ready admin dashboard template that provides:

- Authentication system (login, register, token refresh)
- Dynamic route/menu loading based on user roles
- Layout system (sidebar, header, tabs, breadcrumbs)
- Theme switching (light/dark mode)
- Internationalisation infrastructure
- Permission-based access control

The original project ships with **5 UI variant apps** (Ant Design Vue, Ant Design Vue Next, Element Plus, Naive UI, TDesign) and demo pages showcasing framework features. We retained only the **Ant Design Vue** variant (`apps/web-antd/`) and removed all others.

## 4. Modifications Made

### 4.1 Removed Unused Apps & Files

The following directories and files were removed to reduce project size and focus on the hydroponic platform:

- `apps/web-ele/` — Element Plus frontend variant
- `apps/web-naive/` — Naive UI frontend variant
- `apps/web-tdesign/` — TDesign frontend variant
- `apps/web-antdv-next/` — Ant Design Vue Next variant
- `docs/` — Official Vben Admin documentation site
- `playground/` — Development testing playground
- `README.md`, `README.zh-CN.md`, `README.ja-JP.md` — Original project READMEs
- `LICENSE`, `tea.yaml` — Original license and sponsorship config

The `pnpm-workspace.yaml` was updated to remove references to deleted workspaces.

### 4.2 Route Restructuring

**File:** `apps/web-antd/src/router/routes/modules/dashboard.ts`

The original dashboard routes (`/analytics` and `/workspace`) were replaced with four hydroponic-specific routes:

| Route Path | Component | Description |
|-----------|-----------|-------------|
| `/overview` | `views/dashboard/overview/index.vue` | Main dashboard with KPIs and environment status |
| `/simulation` | `views/dashboard/simulation/index.vue` | Interactive growth parameter simulation |
| `/comparison` | `views/dashboard/comparison/index.vue` | Baseline vs AI-optimised scenario comparison |
| `/history` | `views/dashboard/history/index.vue` | Historical environment data browser |

**Files:** `apps/web-antd/src/router/routes/modules/demos.ts` and `vben.ts`

Both were cleared to export empty route arrays, removing all original demo and project-info pages from the sidebar.

### 4.3 New Dashboard Pages

#### 4.3.1 Overview (`views/dashboard/overview/index.vue`)

- **KPI Cards**: Displays four key metrics using Ant Design `Statistic` components — Predicted Growth Rate, Yield Score, Health Score, and Days to Harvest.
- **Growth Trend Chart**: An ECharts line chart showing 30-day growth data with gradient area fill.
- **Environment Gauges**: Three ECharts gauge charts displaying real-time pH, EC (Electrical Conductivity), and Water Temperature values.

#### 4.3.2 Growth Simulation (`views/dashboard/simulation/index.vue`)

- **Parameter Controls**: Left panel with Ant Design `Slider` components for adjusting Light Hours, pH, EC, Water Temperature, Air Temperature, and Humidity. Includes a `Select` dropdown for plant type (Lettuce, Tomato, Basil, Strawberry).
- **Simulation Chart**: Right panel with an ECharts line chart that reactively updates when any parameter changes. Growth data is computed using a weighted formula based on parameter deviations from optimal values.
- **Reactive Computation**: Uses Vue `computed` properties and `watch` to recalculate and re-render the chart whenever a slider value changes.

#### 4.3.3 Scenario Comparison (`views/dashboard/comparison/index.vue`)

- **Parameter Display**: Two Ant Design `Descriptions` cards showing Baseline and AI-Optimised parameter sets side by side.
- **Growth Curve Overlay**: ECharts line chart with two series (Baseline in blue, AI-Optimised in green) for visual comparison.
- **Metrics Bar Chart**: ECharts bar chart comparing final yield, growth rate, and resource efficiency between the two scenarios.

#### 4.3.4 History (`views/dashboard/history/index.vue`)

- **Environment History Chart**: Multi-series ECharts line chart displaying pH, EC, Water Temperature, and Humidity trends over 30 days.
- **Data Table**: Ant Design `Table` component with pagination showing tabular environment data (Date, pH, EC, Water Temp, Humidity, Light Hours).

### 4.4 Mock Backend Menu Data

**File:** `apps/backend-mock/utils/mock-data.ts`

- Replaced `dashboardMenus` with hydroponic routes (Overview, Simulation, Comparison, History) using correct route paths and icon names.
- Removed the `createDemosMenus()` function entirely.
- Simplified `MOCK_MENUS` to return only dashboard menus for all user roles.
- Updated all user `homePath` values from `/analytics` or `/workspace` to `/overview`.

### 4.5 Default Home Path

**File:** `packages/@core/preferences/src/config.ts`

Changed `defaultHomePath` from `'/analytics'` to `'/overview'` so users land on the hydroponic overview page after login.

### 4.6 Locale / Internationalisation Updates

**File:** `apps/web-antd/src/locales/langs/en-US/page.json`

```json
{
  "dashboard": {
    "title": "Dashboard",
    "overview": "Overview",
    "simulation": "Growth Simulation",
    "comparison": "Scenario Comparison",
    "history": "History"
  }
}
```

**File:** `apps/web-antd/src/locales/langs/zh-CN/page.json`

```json
{
  "dashboard": {
    "title": "仪表盘",
    "overview": "总览",
    "simulation": "生长模拟",
    "comparison": "方案对比",
    "history": "历史记录"
  }
}
```

### 4.7 Vite Proxy Configuration

**File:** `apps/web-antd/vite.config.ts`

Added comments and a prepared (commented-out) proxy configuration for switching from the Nitro mock server (port 5320) to the FastAPI backend (port 8000).

### 4.8 Build Script Fix

**File:** `internal/node-utils/scripts/build.mjs`

Fixed a bug where `spawnSync` failed when the project path contained spaces. Arguments passed to the shell are now properly quoted.

### 4.9 FastAPI Backend (Prepared)

**Directory:** `apps/backend-fastapi/`

A Python FastAPI backend was scaffolded to eventually replace the Nitro mock server:

| File | Purpose |
|------|---------|
| `app/main.py` | FastAPI application with CORS middleware and router registration |
| `app/utils.py` | JWT token creation/verification and standardised response helpers |
| `app/mock_data.py` | User credentials, menu definitions, and access codes |
| `app/routers/auth.py` | Login, logout, token refresh, and access code endpoints |
| `app/routers/user.py` | User info endpoint |
| `app/routers/menu.py` | Dynamic menu endpoint |
| `app/routers/hydroponic.py` | Growth simulation, history data, and overview KPI endpoints |
| `requirements.txt` | Python dependencies (FastAPI, uvicorn, PyJWT, pydantic) |
| `run.py` | Entry point to start the server |

> **Note:** The FastAPI backend is prepared but not yet active. The frontend currently uses the Nitro mock server.

## 5. Project Structure (After Modifications)

```
vue-vben-admin/
├── apps/
│   ├── web-antd/              # Main frontend application (Ant Design Vue)
│   ├── backend-mock/          # Nitro mock API server (active)
│   └── backend-fastapi/       # FastAPI Python backend (prepared)
├── packages/                  # Shared libraries (@core, utils, locales, etc.)
├── internal/                  # Build tooling (vite-config, lint-configs, etc.)
├── scripts/                   # Build & deployment scripts
├── turbo.json                 # Turborepo configuration
├── pnpm-workspace.yaml        # Monorepo workspace definition
└── package.json               # Root package with dev/build commands
```

## 6. How to Run

### Prerequisites

- **Node.js** >= 20
- **pnpm** >= 9

### Development Server

```bash
# Install dependencies
pnpm install

# Start dev server (frontend + mock backend)
pnpm dev
```

The application will be available at `http://localhost:5666/`.

**Login credentials:** `vben` / `123456`

### Future: FastAPI Backend

```bash
cd apps/backend-fastapi
pip install -r requirements.txt
python run.py
```

Then update the Vite proxy in `apps/web-antd/vite.config.ts` to point to `http://localhost:8000`.

## 7. Key Technical Decisions

1. **Subtractive approach**: Instead of building from scratch, we started with a mature admin template and removed unnecessary parts, preserving the authentication system, layout, routing infrastructure, and build tooling.

2. **Monorepo architecture retained**: The pnpm workspace + Turborepo setup was kept to benefit from shared packages (`@vben/locales`, `@vben/preferences`, `@vben/plugins`, etc.).

3. **ECharts via composable**: All charts use the `useEcharts` composable from `@vben/plugins/echarts`, which handles initialisation, responsive resizing, and theme switching automatically.

4. **Reactive simulation**: The Growth Simulation page uses Vue's reactivity system (`ref`, `computed`, `watch`) to recalculate chart data in real-time as users adjust sliders.

5. **i18n-ready**: All page titles use translation keys (`$t('page.dashboard.overview')`), making the platform ready for multi-language deployment.

6. **Backend-agnostic frontend**: The frontend communicates through a Vite dev proxy, making it trivial to switch between the Nitro mock server and the FastAPI production backend by changing one proxy URL.
