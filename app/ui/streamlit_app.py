import streamlit as st
import requests
import pandas as pd
import plotly.io as pio

API_URL = "http://127.0.0.1:8000/ask"

st.set_page_config(
    page_title="AI BI Analyst",
    layout="wide"
)

st.title("AI BI Analyst")

question = st.text_input(
    "Ask a business question"
)

if st.button("Analyze"):

    if question:

        response = requests.post(
            API_URL,
            json={
                "question": question
            }
        )

        st.write("Status Code:", response.status_code)
        st.write("Response Text:")
        st.code(response.text)

        result = response.json()

        st.subheader("Generated SQL")
        st.code(result["sql"])

        st.subheader("Insight")
        st.write(result["insight"])

        rows = result["rows"]

        if rows:

            df = pd.DataFrame(rows)

            st.subheader("Results")
            st.dataframe(df)

            if "chart" in result and result["chart"]:

                fig = pio.from_json(
                    result["chart"]
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )