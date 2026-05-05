import streamlit as st
from Weather_Agents import agent

# Page config
st.set_page_config(
    page_title="Indian City News & Weather Agent",
    page_icon="🌦️",
    layout="centered"
)

# Title
st.title("🌦️ Indian City Intelligence Agent")
st.markdown(
    "Get **latest weather 🌤️** and **local news 📰** from Indian cities."
)

# Input box
user_input = st.text_input(
    "Enter your query",
    placeholder="Example: What is the weather and latest news in Bhopal?"
)

# Button
if st.button("Get Update 🚀"):

    if user_input:

        with st.spinner("Fetching city updates..."):

            result = agent.invoke({
                "messages": [{"role": "user", "content": user_input}]
            })

            response = result["messages"][-1].content

        st.success("Result")

        st.markdown(response)

    else:
        st.warning("Please enter a query first.")

# Footer
st.markdown("---")
st.caption("Powered by Mistral AI • Tavily Search • OpenWeather")