import streamlit as st

st.set_page_config(page_title="Pinterest Demo", layout="wide")

st.title("Pinterest Website Demo")
st.write("A simple Streamlit app that tries to display the Pinterest website using an iframe.")

pinterest_url = "https://www.pinterest.com/"

# Embed website
st.components.v1.iframe(src=pinterest_url, width=1200, height=800)
