import streamlit as st
import requests
import os

from dotenv import load_dotenv

load_dotenv()
base_url = os.getenv("BASE_URL")

options = ["入库", "出库"]
selection = st.segmented_control(
    "操作", options
)

if selection == "入库":
    try:
        response = requests.get(f"{base_url}/warehouses/")
        warehouse_list = []
        all_warehouses = response.json()
        for warehouse in all_warehouses:
            warehouse_list.append(warehouse['name'])

        response = requests.get(f"{base_url}/products/")
        product_list = []
        all_products = response.json()
        for product in all_products:
            product_list.append(product['name'])

    except Exception as e:
        st.error(f"无法连接后端服务：{e}")
        st.stop()

    with st.form("inbound_form"):
        st.write("入库单")
        select_wh = st.selectbox("请选择入库仓库",warehouse_list,index=None,
                                 placeholder="选择一个仓库...")
        select_prod = st.selectbox("请选择入库商品",product_list,index=None,
                                 placeholder="选择一个商品...")
        quantity = st.number_input("请输入入库数量",value=None,
                                    placeholder="输入一个数字...",step=1,required=True)
        slot_location = st.text_input("请输入入库的货位",value=None,placeholder="请输入货位名，例如:A-01-02",validate=r"[A-Za-z]-[0-9]+-[0-9]+")
        submitted = st.form_submit_button("确认入库")
        if submitted:
            select_wh = next(wh['id'] for wh in all_warehouses if wh['name'] == select_wh)
            select_prod = next(prod['id'] for prod in all_products if prod['name'] == select_prod)
            response = requests.post(f"{base_url}/inventory/inbound",json={'warehouse_id':select_wh,"product_id":select_prod,"quantity":quantity,"slot_location":slot_location})
            if response.status_code == 201:
                st.success("入库成功！")
            else:
                st.error(f"入库失败: {response.json().get('detail', '未知错误')}")

elif selection == "出库":
    try:
        response = requests.get(f"{base_url}/warehouses/")
        warehouse_list = []
        all_warehouses = response.json()
        for warehouse in all_warehouses:
            warehouse_list.append(warehouse['name'])

        response = requests.get(f"{base_url}/products/")
        product_list = []
        all_products = response.json()
        for product in all_products:
            product_list.append(product['name'])

    except Exception as e:
        st.error(f"无法连接后端服务：{e}")
        st.stop()

    with st.form("outbound_form"):
        st.write("出库单")
        select_wh = st.selectbox("请选择出库仓库",warehouse_list,index=None,
                                 placeholder="选择一个仓库...")
        select_prod = st.selectbox("请选择出库商品",product_list,index=None,
                                 placeholder="选择一个商品...")
        quantity = st.number_input("请输入出库数量",value=None,
                                    placeholder="输入一个数字...",step=1,required=True)
        submitted = st.form_submit_button("确认出库")
        if submitted:
            select_wh = next(wh['id'] for wh in all_warehouses if wh['name'] == select_wh)
            select_prod = next(prod['id'] for prod in all_products if prod['name'] == select_prod)
            response = requests.post(f"{base_url}/inventory/outbound",json={'warehouse_id':select_wh,"product_id":select_prod,"quantity":quantity})
            if response.status_code == 200:
                st.success("出库成功！")
            else:
                st.error(f"出库失败: {response.json().get('detail', '未知错误')}")
