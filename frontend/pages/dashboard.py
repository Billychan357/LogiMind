import streamlit as st
import requests
import os

from dotenv import load_dotenv

load_dotenv()
base_url = os.getenv("BASE_URL")

try:
    response = requests.get(f"{base_url}/warehouses/")
    warehouse = response.json()

    response = requests.get(f"{base_url}/products/")
    products = response.json()

    order_count = 0
    for warehouse_id in range(len(warehouse)):
        response = requests.get(f"{base_url}/orders/{warehouse_id+1}")
        order_count += len(response.json())

    response = requests.get(f"{base_url}/inventory/alerts")
    alert_list = response.json()

except Exception as e:
    st.error(f"无法连接后端服务：{e}")
    st.stop()

st.title("Logimind - 端到端的智能物流 AI")
st.caption("实时展示仓储运营状态，数据每 30 秒自动刷新")
st.divider()

col1,col2,col3 = st.columns(3)
col1.metric(label="总仓库数",value=len(warehouse))
col2.metric(label="总商品数",value=len(products))
col3.metric(label="总订单数",value=order_count)
st.divider()

st.subheader("预警表")
st.markdown("这个表格展示所有库存**低于**安全线的商品")
st.dataframe(alert_list)
st.divider()

try:
    warehouse_id = st.number_input("请输入你想要查询的仓库编号",value=None,
                                placeholder="输入一个数字...",step=1,
                                required=True,max_value=len(warehouse))
    if warehouse_id:
        response = requests.get(f"{base_url}/inventory/{warehouse_id}")
        st.bar_chart(response.json(),x="product_id",y="quantity",horizontal=True)
except Exception as e:
    st.error(f"无法连接后端服务：{e}")
    st.stop()