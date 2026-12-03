from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"

if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import streamlit as st

st.set_page_config(
    page_title="MyTravelHelper",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded",
)

pages = [
    st.Page("app_pages/overview.py", title="Overview",
            icon=":material/dashboard:", default=True),
    st.Page("app_pages/review_intelligence.py",
            title="Review Intelligence", icon=":material/rate_review:"),
    st.Page("app_pages/request_understanding.py",
            title="Request Understanding", icon=":material/travel_explore:"),
    st.Page("app_pages/topic_explorer.py",
            title="Topic Explorer", icon=":material/topic:"),
    st.Page("app_pages/model_lab.py",
            title="Model Lab", icon=":material/hub:"),
    st.Page("app_pages/methodology.py",
            title="Methodology", icon=":material/menu_book:"),
]

navigation = st.navigation({"MyTravelHelper": pages})
navigation.run()
