import streamlit as st
from txc_agent import get_travel_plan

st.set_page_config(page_title="AI旅行管家", page_icon="🌍")

st.title("🌍 AI私人旅行管家")

# 👇 用户输入（替代 city = "杭州"）
city = st.text_input("请输入旅行城市", placeholder="例如：杭州 / 东京 / 上海")

# 按钮触发
if st.button("🚀 生成旅行攻略"):

    if not city:
        st.warning("请输入城市哦～")
        st.stop()

    with st.spinner("AI正在规划你的旅程中..."):
        result = get_travel_plan(city)

    st.success("攻略生成完成！")
    st.markdown(result)