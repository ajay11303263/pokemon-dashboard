import streamlit as st
import pandas as pd

st.set_page_config(page_title="Pokemon Dashboard", layout="wide")

st.title("⚡ Pokémon Dashboard")

# Load CSV
df = pd.read_csv("Pokemon.csv")

st.write(df.head())

st.success("App is running successfully 🚀")