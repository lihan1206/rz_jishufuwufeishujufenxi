# 技术服务费数据分析与可视化系统

本系统是一款专为企业设计的数据管理与分析工具，旨在高效管理技术服务费记录，并通过 ECharts 仪表盘直观展示业务趋势。

## 🛠 技术栈
- **前端**: Vue 3 + Vite + Element Plus + ECharts + Tailwind CSS
- **后端**: FastAPI (Python 3.11) + SQLAlchemy + Pydantic
- **数据库**: MySQL 8.0
- **部署**: Docker + Docker Compose

## 🚀 🚀 启动指南 (How to Run)
1. 确保已安装并启动 Docker Desktop。
2. 在项目根目录下执行以下命令：
   ```bash
   docker compose up --build
   ```
3. 等待容器启动完成。首次启动会自动执行 `init_db.py` 进行数据库初始化并注入演示数据。

## 🔗 服务地址 (Services)
- **前端页面**: [http://localhost:3000](http://localhost:3000)
- **后端接口文档**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **数据库地址**: `localhost:3306` (用户名: `root`, 密码: `root`)

## 🧪 测试账号
- **用户名**: `admin`
- **密码**: `123456`

## ✨ 核心亮点
- **全中文化**: 界面所有文本及实时反馈均采用中文，符合国内用户习惯。
- **现代化 UI**: 响应式设计，完美适配移动端与 PC 端。
- **UI 删除确认**: 严禁原生确认框，所有关键删除动作均通过精美的 Element Plus 消息盒子确认。
- **数据可视化**: 动态图表展示收入趋势与项目占比，支持多维度筛选。
- **一键部署**: 复杂的全栈环境仅需一个命令即可拉起，真正实现开箱即用。
