import streamlit as st

st.set_page_config(page_title="AI DEVOPS TICKETING PORTAL", layout="wide")
st.title("AI DEVOPS TICKETING PORTAL (step 1 setup)")
st.info("Docker + Streamlit base is running. Next Step: FastAPI backend, AI triage, and Slack webhook.")

with st.form("ticket_form"):
    title = st.text_input("Issue_Summary", placeholder="Nginx container restarting in prod")
    severity = st.selectbox("Severity", ["Low", "Medium", "High"])
    submitted = st.form_submit_button("Preview Ticket")
    if submitted and title:
        st.success(f"Drafted: [{severity}] {title}")

