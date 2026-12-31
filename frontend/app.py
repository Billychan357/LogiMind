import streamlit as st

st.title("LogiMind 🧠📦")
st.markdown("**用自然语言驱动的智能仓储与配送调度系统**")
st.markdown("LogiMind 是一个端到端的智能物流演示系统：后端基于 FastAPI + SQLAlchemy 提供仓储管理服务，\
路径规划由 Google OR-Tools 求解,AI 调度助手基于 LangChain + DeepSeek 实现工具自动调用，\
前端使用 Streamlit + Folium 构建，整体以 Docker 容器化部署于云服务器。")
st.markdown(":orange-badge[⚠️ 本站为技术演示项目，所有仓库、商品与订单均为模拟数据，可放心操作。]")
st.divider()

col1,col2,col3,col4 = st.columns(4)
col1.page_link("pages/dashboard.py", label="仪表盘", icon="📊")
col2.page_link("pages/map.py", label="地图", icon="🗺️")
col3.page_link("pages/chat.py", label="聊天", icon="💬")
col4.page_link("pages/operate.py", label="操作", icon="💼")

with st.expander("📊 **仪表盘 —— 运营总览**"):
    st.markdown("- **核心指标**：仓库总数、商品总数、订单总数一目了然")
    st.markdown("- **库存预警表**：自动列出所有低于安全库存线的商品，含仓库、SKU、当前库存、安全线与货位")
    st.markdown("- **库存分布图**：输入仓库编号，以柱状图查看该仓库各商品的库存水位")

with st.expander("🗺️ **地图 —— 配送路线可视化**"):
    st.markdown("- 选择仓库后，地图标注仓库位置（红色标记）与全部**待配送**订单")
    st.markdown("- 点击「规划路线」,OR-Tools 求解**带容量约束的多车辆路径问题(CVRP)**，自动完成订单分配与配送顺序优化")
    st.markdown("- 不同颜色的折线代表不同车辆的行驶路径，送完自动回仓")
    st.markdown("- 支持一键清除路线；切换仓库时自动重置")

with st.expander("💬 **聊天 —— AI 调度助手**"):
    st.markdown("- 用一句自然语言下达指令，Agent 自动调用后端工具完成：")
    st.markdown("  **库存查询、预警汇总、入库 / 出库、订单查询、配送路线规划**")
    st.markdown("- 支持多轮对话：可以追问、补充条件、让 AI 先确认再执行")
    st.markdown("- 试试问它：*\"上海仓有哪些库存预警？\"* 或 *\"帮我把 50 件商品 1 入库到仓库 1 的 A-01-01\"*")
    st.markdown(":orange-badge[- 🔒 本页需访问密码]")

with st.expander("💼 **操作 —— 表单式出入库**"):
    st.markdown("- **入库**：选择仓库与商品，填写数量与货位（货位格式自动校验，如 `A-01-02`)")
    st.markdown("- **出库**：库存不足等业务异常会给出明确提示，不会产生脏数据")
    st.markdown("- 与聊天页共用同一套后端服务——在这里的操作会实时反映到仪表盘和 AI 的回答中")
st.divider()

st.info("**推荐体验路线**：仪表盘看预警 → 地图规划一条配送路线 → 聊天页让 AI 执行一笔出库 → 回仪表盘看数字变化。",icon="🧭")
st.caption("🛠️ 技术栈:FastAPI · SQLAlchemy · OR-Tools · LangChain · DeepSeek · Streamlit · Folium · Docker · Nginx")
