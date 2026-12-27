from dotenv import load_dotenv
from streamlit_folium import st_folium

import streamlit as st
import requests
import os
import folium

load_dotenv()
base_url = os.getenv("BASE_URL")

with st.sidebar:
    page = st.radio(
        label="导航",
        options=["仪表盘","地图","聊天","操作"]
    )

try:
    response = requests.get(f"{base_url}/warehouses")
    warehouse = response.json()

    response = requests.get(f"{base_url}/products")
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

if page == "仪表盘":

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

elif page == "地图":
    if "routes" not in st.session_state:
        st.session_state.routes = None

    warehouse_name_list = [wh['name'] for wh in warehouse]
    warehouse_option = st.selectbox(
        "请选择你想要查看的仓库",
        warehouse_name_list
    )
    try:
        selected_wh = next(wh for wh in warehouse if wh['name'] == warehouse_option)
        if "current_warehouse_id" not in st.session_state:
            st.session_state.current_warehouse_id = None
        if st.session_state.current_warehouse_id != selected_wh['id']:
            st.session_state.routes = None
            st.session_state.current_warehouse_id = selected_wh['id']

        response = requests.get(f"{base_url}/orders/{selected_wh['id']}")
        all_orders = response.json()
        order_list = [order for order in all_orders if order.get('status') == 'pending']
    except Exception as e:
        st.error(f"无法连接后端服务：{e}")
        st.stop()

    left,right = st.columns(2)
    if left.button("规划路线",type="primary"):
        route_req = {'warehouse_id':selected_wh['id'],
                    'order_ids':[order['id'] for order in order_list]}
        response = requests.post(f"{base_url}/routing/plan",json=route_req)
        if response.status_code == 201:
            route_result = response.json()
            st.session_state.routes = route_result['routes'] 
        else:
            st.session_state.routes = None 
            error_detail = response.json().get("detail", "未知错误")
            st.error(f"规划失败: {error_detail}")
            st.stop()
    if right.button("清除路线"):
        st.session_state.routes = None

    map = folium.Map(location=[selected_wh['location_lat'],selected_wh['location_lng']],zoom_start=10)
    folium.Marker(location=[selected_wh['location_lat'],selected_wh['location_lng']],icon=folium.Icon(color="red"),popup="仓库",tooltip="仓库").add_to(map)
    if not order_list:
        st.info("该仓库目前没有待配送的订单。")
    else:
        for order in order_list:
            folium.Marker(location=[order['dest_lat'],order['dest_lng']],popup=f"订单{order['id']}",tooltip=f"订单{order['id']}").add_to(map)
    if st.session_state.routes:
        colors = ["blue", "green", "orange", "red", "purple"]
        for route in st.session_state.routes:
            location_list = [[selected_wh['location_lat'],selected_wh['location_lng']]]
            for ord_id in route['stops']:
                lat = next(order['dest_lat'] for order in order_list if order['id'] == ord_id) 
                lng = next(order['dest_lng'] for order in order_list if order['id'] == ord_id)
                location_list.append([lat,lng])
            location_list.append([selected_wh['location_lat'], selected_wh['location_lng']])
            folium.PolyLine(locations=location_list,weight=3,tooltip=f"车辆{route['vehicle_id']}",color=colors[route['vehicle_id']]).add_to(map)

    st_data = st_folium(map,width=725)


