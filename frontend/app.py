import streamlit as st

st.title("Logimind - 端到端的智能物流 AI")
st.caption("实时展示仓储运营状态，数据每 30 秒自动刷新")
st.divider()

st.page_link("pages/dashboard.py", label="仪表盘", icon="📊",)
st.page_link("pages/map.py", label="地图", icon="🗺️")
st.page_link("pages/chat.py", label="聊天", icon="💬")
st.page_link("pages/operate.py", label="操作", icon="💼")