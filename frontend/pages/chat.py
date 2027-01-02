import streamlit as st
import requests
import os

from dotenv import load_dotenv

load_dotenv()
base_url = os.getenv("BASE_URL")

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    if not os.getenv("DEMO_PASSWORD") :
        st.error("服务器未配置密码")
        st.stop()
    
    pwd = st.text_input("请输入访问密码", type="password")
    if pwd:
        if pwd == os.getenv("DEMO_PASSWORD"):
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("密码错误")
    st.stop() 

if "messages" not in st.session_state:
    st.session_state.messages = []
st.session_state.messages = st.session_state.messages[-20:]
for message in st.session_state.messages:
    display_role = "user" if message["role"] == "human" else "assistant"
    with st.chat_message(display_role):
        st.markdown(message["content"])

if prompt := st.chat_input("今天想做什么？"):
    try:
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.spinner("思考中..."):
            real_ip = st.context.headers.get("x-real-ip")
            headers = {'X-Client-IP':real_ip} if real_ip else {}
            response = requests.post(f"{base_url}/agent/",json={'message':prompt,'history':st.session_state.messages},
                                     headers=headers,stream=True)
            ai_msg = []
            if response.status_code == 201:
                def get_stream_output():
                    for chunk in response.iter_content(chunk_size=None,decode_unicode=True):
                        ai_msg.append(chunk)
                        yield chunk
            elif response.status_code == 429:
                st.warning(response.json().get('detail','未知错误'))
                st.stop()
            else:
                st.error(f"AI 回复失败: {response.json().get('detail', '未知错误')}")
                st.stop()
        
        with st.chat_message("assistant"):
            st.write_stream(get_stream_output())
            st.session_state.messages.append({"role": "human", "content": prompt})
            st.session_state.messages.append({"role": "ai", "content": "".join(ai_msg)})

    except Exception as e:
        st.error(f"无法连接后端服务：{e}")
        st.stop()