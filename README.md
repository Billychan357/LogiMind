# LogiMind 🧠📦

> **基于大模型的智能仓储与配送调度 Agent**
> 用自然语言驱动物流决策，让仓储管理与路径规划化繁为简。

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-green?logo=fastapi)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-red?logo=sqlalchemy)
![Docker](https://img.shields.io/badge/Docker-Ready-blue?logo=docker)
![Status](https://img.shields.io/badge/Status-In%20Progress-yellow)

## 📖 项目简介

**LogiMind** 是一个端到端的智能物流 AI 应用。用户只需通过自然语言与调度 Agent 对话，Agent 即可自动理解意图，并调用底层的**仓储管理服务**和**路径规划算法**，完成入库/出库、库存预警、多车辆配送路线优化（VRP）等复杂任务，最终在地图上可视化展示结果。

本项目旨在探索大语言模型（LLM）在传统运筹优化与业务系统中的落地应用（Agent + Function Calling）。

---

## ✨ 核心功能

### ✅ 已完成 (Phase 1)
- **高可用后端骨架**：基于 FastAPI 构建异步 RESTful API。
- **关系型数据模型**：使用 SQLAlchemy 2.0 设计了包含仓库、商品、库存、订单、车辆等 7 张核心业务表。
- **容器化支持**：提供完整的 `Dockerfile` 与 `docker-compose.yml`，支持一键部署与数据卷持久化。

### 🚧 开发中 / 计划实现 (Phase 2-4)
- **智能仓储管理 (WMS)**：商品入库/出库流转、实时库存查询、低于安全阈值自动预警、货位智能分配。
- **运筹路径规划**：集成 Google OR-Tools，解决带容量约束和时间窗的多车辆路径问题 (CVRP)。
- **AI Agent 核心**：基于 LangChain 构建 Agent，集成 DeepSeek / Qwen API，实现意图识别与工具自动调用 (Function Calling)。
- **可视化交互前端**：基于 Streamlit 构建对话界面，结合 Folium (Leaflet) 实现配送路线的地图动态渲染。

---

## 🛠️ 技术栈

| 层级 | 技术选型 | 说明 |
| :--- | :--- | :--- |
| **后端框架** | `FastAPI`, `Uvicorn` | 高性能异步 Web 框架 |
| **数据库 ORM** | `SQLAlchemy 2.0`, `Pydantic` | 声明式模型与数据校验 |
| **数据库** | `SQLite` (开发) / `PostgreSQL` (生产) | 关系型数据存储 |
| **AI / 算法** | `LangChain`, `DeepSeek API`, `Qwen API` | LLM 编排与 Function Calling |
| **运筹优化** | `Google OR-Tools` | 车辆路径规划 (VRP/TSP) 求解器 |
| **前端展示** | `Streamlit`, `Folium` | 纯 Python 快速构建数据看板与地图 |
| **DevOps** | `Docker`, `Docker Compose` | 环境隔离与容器化部署 |

---

## 🚀 快速开始 (Quick Start)

### 方式一：本地运行 (推荐开发使用)

1. **克隆仓库**

    ```bash
    git clone https://github.com/your-username/LogiMind.git
    cd LogiMind
    ```

2. **创建并激活虚拟环境**

    ```bash
    python -m venv .venv
    source .venv/bin/activate  # Windows 使用: .venv\Scripts\activate
    ```

3. **安装依赖**

    ```bash
    pip install -r requirements.txt
    ```

4. **启动服务**

    *(确保项目根目录下存在 `data/` 文件夹用于存放 SQLite 数据库)*

    ```bash
    uvicorn app.main:app --reload
    ```

5. **访问接口**
    - 健康检查：`http://127.0.0.1:8000/health`
    - API 文档 (Swagger UI)：`http://127.0.0.1:8000/docs`

### 方式二：Docker 运行

```bash
# 构建并启动容器
docker-compose up --build -d

# 查看日志
docker-compose logs -f app
```

*注：数据库文件将持久化保存在宿主机的 `./data/` 目录中。*

---

## 🗺️ 数据库 ER 设计 (核心表)

- `warehouses`: 仓库物理信息与容量
- `products`: 商品 SKU 与安全库存阈值
- `inventory`: 仓库-商品-货位 映射关系
- `inbound_record` / `outbound_record`: 出入库流水账单
- `orders`: 客户配送订单 (包含经纬度坐标)
- `vehicles`: 运输车辆 (容量与最大订单数限制)

---

## 📅 项目 Roadmap (12周开发计划)

- [x] **W1**: 项目初始化、数据库设计、FastAPI 骨架、Docker 化
- [ ] **W2**: 仓储管理服务 (CRUD、出入库逻辑、库存预警 API)
- [ ] **W3**: 路径规划服务 (接入 OR-Tools 解决 VRP 问题)
- [ ] **W4**: 数据模拟与灌库 (Faker 生成逼真物流流水数据)
- [ ] **W5**: AI Agent 核心 (LangChain 接入大模型，实现 Function Calling)
- [ ] **W6**: Agent 体验优化 (多轮对话、错误处理、Prompt 工程)
- [ ] **W7-W9**: Streamlit 前端开发 (对话页、地图可视化、数据看板)
- [ ] **W10**: 前后端联调与集成测试
- [ ] **W11**: 阿里云 ECS 部署与 Nginx 配置
- [ ] **W12**: 文档完善、录屏演示、作品集交付

---

## 🤝 贡献与许可

本项目为个人学习与技术探索项目，欢迎提出 Issue 或交流讨论。
