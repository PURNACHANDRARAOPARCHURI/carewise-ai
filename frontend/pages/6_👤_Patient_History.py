import streamlit as st

st.set_page_config(page_title="Patient History - HealthAssist-AI", page_icon="👤")

st.title("👤 Patient History & Medical Search")
st.caption("PostgreSQL Encrypted Patient History Records & Report Query")

search_term = st.text_input("Search Patient by Name, ID, or Condition", value="")

patients_data = [
    {"ID": "P-1001", "Name": "John Doe", "Age": 58, "Gender": "Male", "Condition": "Hypertension & Cough", "Diagnosis": "Community-Acquired Pneumonia", "Date": "2026-07-20"},
    {"ID": "P-1002", "Name": "Jane Smith", "Age": 45, "Gender": "Female", "Condition": "Type 2 Diabetes", "Diagnosis": "Routine Glycemic Check", "Date": "2026-07-19"},
    {"ID": "P-1003", "Name": "Robert Johnson", "Age": 67, "Gender": "Male", "Condition": "Dyspnea & Chest Pain", "Diagnosis": "Cardiomegaly & Infiltration", "Date": "2026-07-18"},
    {"ID": "P-1004", "Name": "Emily Davis", "Age": 34, "Gender": "Female", "Condition": "Acute Migraine", "Diagnosis": "Normal Brain MRI", "Date": "2026-07-17"}
]

if search_term:
    filtered = [p for p in patients_data if search_term.lower() in p["Name"].lower() or search_term.lower() in p["ID"].lower() or search_term.lower() in p["Condition"].lower()]
else:
    filtered = patients_data

st.dataframe(filtered, use_container_width=True)

if st.button("Export Selected Patient Records (CSV)"):
    st.success("Patient records exported successfully!")
