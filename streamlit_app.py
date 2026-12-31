import csv
from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="Garmin Connect IQ 177-Device Specs Explorer | WristDial",
    page_icon="⌚",
    layout="wide",
)

st.title("Garmin Connect IQ 177-Device Hardware & Screen Specs Explorer")
st.markdown(
    """
    Open MIT-licensed hardware matrix maintained by **[WristDial](https://wristdial.com/)** — the 100% pure-free catalog of **1,193** Garmin Connect IQ watch faces (`738`) and offline utility apps (`455`) across **177** Garmin devices in **28** languages, with zero 24-hour trial locks.

    **Explore WristDial:**
    - [WristDial Free Garmin Watch Faces & Apps](https://wristdial.com/)
    - [Garmin Device Spec & Battery Comparison Tool](https://wristdial.com/compare/)
    - [Connect IQ Developer & Resolution Tools](https://wristdial.com/tools/)
    - [Watch Face Studio & Preview](https://wristdial.com/studio/)
    - [Offline Vector Map & Navigation Catalog](https://wristdial.com/maps/)
    - [AI Watch Face Skill for Connect IQ](https://wristdial.com/ai-watchface-skill/)
    """
)

csv_path = Path(__file__).parent / "data" / "garmin_devices_177.csv"
rows = []
if csv_path.exists():
    with csv_path.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

col1, col2 = st.columns(2)
q = col1.text_input("Filter by device name or family (e.g. fenix, forerunner, instinct)", "")
screens = sorted({r.get("screen", "") for r in rows if r.get("screen")})
screen_filter = col2.selectbox("Screen Type", ["All"] + screens)

filtered = [
    r for r in rows
    if (not q or q.lower() in (r.get("name", "") + " " + r.get("family", "")).lower())
    and (screen_filter == "All" or r.get("screen") == screen_filter)
]

st.metric("Matching Garmin Connect IQ Devices", len(filtered))
st.dataframe(filtered, use_container_width=True)
st.caption("MIT Dataset by WristDial — https://wristdial.com")
