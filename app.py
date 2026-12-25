"""Una Navidad para Merci. Edita textos.json para personalizar la experiencia."""
import json
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="Para ti, Vaquerita 🎄", page_icon="🎁", layout="wide")
st.markdown("""<style>
  .stApp { background: #fff8ed; }
  .block-container { padding: 0.3rem 0.5rem 1rem; max-width: 1200px; }
  header[data-testid="stHeader"] { background: transparent; height: 0; }
  #MainMenu, footer { visibility: hidden; }
</style>""", unsafe_allow_html=True)

with (ROOT / "textos.json").open(encoding="utf-8") as file:
    content = json.load(file)

christmas = components.declare_component("navidad_vaquerita", path=str(ROOT / "frontend"))
christmas(content=content, key="regalo-merci", default=None)
