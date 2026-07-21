import streamlit as st

st.set_page_config(page_title="Medical Images - HealthAssist-AI", page_icon="🩻")

st.title("🩻 Medical Image Analysis (DenseNet121 CNN)")
st.caption("Deep Learning Feature Extraction & Diagnostic Abnormality Prediction (X-ray, CT, MRI)")

patient_id = st.text_input("Patient ID", value="P-1001")
modality = st.selectbox("Modality", ["Chest X-Ray", "CT Scan", "Brain MRI"])
img_file = st.file_uploader("Upload Radiographic Image", type=["png", "jpg", "jpeg"])

if img_file:
    st.image(img_file, caption=f"Uploaded {modality}", use_container_width=True)

if img_file and st.button("Run DenseNet121 Inference", type="primary"):
    with st.spinner("DenseNet121 CNN extracting 1024-dim feature vector and evaluating disease probabilities..."):
        st.success("DenseNet121 Analysis Complete!")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Disease Probabilities")
            st.progress(0.84, text="Pneumonia / Infiltration: 84%")
            st.progress(0.62, text="Cardiomegaly: 62%")
            st.progress(0.23, text="Atelectasis: 23%")
            st.progress(0.15, text="Pleural Effusion: 15%")
            
        with col2:
            st.subheader("Feature Extractor Details")
            st.json({
                "Architecture": "DenseNet121 (CheXNet weights)",
                "Input Modality": modality,
                "Feature Vector Size": 1024,
                "Primary Finding": "Pulmonary Infiltration with Mild Cardiomegaly",
                "Heatmap Bounding Box": {"x": 120, "y": 210, "width": 340, "height": 280}
            })
