import streamlit as st
import requests
import matplotlib.pyplot as plt
import datetime

# --- PAGE CONFIG ---
st.set_page_config(page_title="AI Radiologist System", page_icon="🩻", layout="wide")

# --- CUSTOM CSS ---
st.markdown("""
    <style>
    .main-header { font-size: 38px; font-weight: 800; color: #2E4053; margin-bottom: 0px;}
    .sub-header { font-size: 16px; color: #7F8C8D; margin-top: 0px; margin-bottom: 20px; font-style: italic;}
    .alert-danger { background-color: #FDEDEC; padding: 15px; border-left: 5px solid #E74C3C; border-radius: 5px; color: #78281F;}
    .alert-success { background-color: #EAFAF1; padding: 15px; border-left: 5px solid #2ECC71; border-radius: 5px; color: #145A32;}
    </style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-header">🩻 EnvisionAI: Enterprise Radiology Dashboard</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Powered by MobileNetV2 Deep Transfer Learning & Grad-CAM Interpretability</p>', unsafe_allow_html=True)
st.divider()

# --- SIDEBAR: PATIENT DATA ---
with st.sidebar:
    st.header("📋 Patient Information")
    patient_id = st.text_input("Patient ID", value="PT-89421")
    patient_age = st.number_input("Age", min_value=1, max_value=120, value=45)
    patient_gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    
    st.divider()
    st.header("📂 Upload Scan")
    uploaded_file = st.file_uploader("Upload Chest X-Ray", type=["jpg", "png", "jpeg"])

# --- HELPER FUNCTION: GENERATE BEAUTIFUL HTML REPORT ---
def generate_html_report(prediction, confidence, probs, labels):
    date_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 1. Determine Dynamic Colors
    if prediction == "Normal":
        theme_color = "#2ECC71" # Green
        bg_color = "#EAFAF1"
    else:
        theme_color = "#E74C3C" # Red
        bg_color = "#FDEDEC"
        
    # 2. Determine Medical Context
    if prediction == "Normal":
        analysis_text = "The AI detected no significant structural abnormalities, opacities, or consolidations in the lung fields. The Grad-CAM heatmap shows a dispersed attention mechanism, consistent with healthy lung tissue."
    elif "Covid" in prediction or "Viral" in prediction:
        analysis_text = "The AI detected patterns consistent with viral infections, likely identifying ground-glass opacities (GGOs) or bilateral infiltrates. Please cross-reference the Grad-CAM heatmap to verify the focal points."
    elif prediction == "Tuberculosis":
        analysis_text = "The AI detected structural anomalies highly correlated with Tuberculosis (e.g., cavitation, apical infiltrates, or nodules). Immediate clinical correlation is recommended."
    else:
        analysis_text = f"The AI detected focal opacities or lobar consolidations indicative of {prediction}. Review the Grad-CAM highlight areas for precise localization."

    # 3. Warning Note (if low confidence)
    warning_html = ""
    if confidence < 0.70:
        sorted_indices = sorted(range(len(probs)), key=lambda i: probs[i], reverse=True)
        second_pred = labels[sorted_indices[1]]
        second_conf = probs[sorted_indices[1]] * 100
        warning_html = f"""
        <div style="background-color: #FEF9E7; padding: 10px; border-left: 4px solid #F1C40F; border-radius: 4px; margin-top: 15px;">
            <p style="margin: 0; color: #7D6608; font-size: 14px;"><b>⚠️ Model Interpretability Note:</b> The confidence score is below 70%. The AI noted <b>{second_pred}</b> as the secondary differential diagnosis ({second_conf:.1f}%). Clinical correlation is strongly advised.</p>
        </div>
        """

    # --- HELPER FUNCTION: GENERATE BEAUTIFUL HTML REPORT ---
def generate_html_report(prediction, confidence, probs, labels):
    date_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 1. Determine Dynamic Colors
    if prediction == "Normal":
        theme_color = "#2ECC71" # Green
        bg_color = "#EAFAF1"
    else:
        theme_color = "#E74C3C" # Red
        bg_color = "#FDEDEC"
        
    # 2. Determine Medical Context
    if prediction == "Normal":
        analysis_text = "The AI detected no significant structural abnormalities, opacities, or consolidations in the lung fields. The Grad-CAM heatmap shows a dispersed attention mechanism, consistent with healthy lung tissue."
    elif "Covid" in prediction or "Viral" in prediction:
        analysis_text = "The AI detected patterns consistent with viral infections, likely identifying ground-glass opacities (GGOs) or bilateral infiltrates. Please cross-reference the Grad-CAM heatmap to verify the focal points."
    elif prediction == "Tuberculosis":
        analysis_text = "The AI detected structural anomalies highly correlated with Tuberculosis (e.g., cavitation, apical infiltrates, or nodules). Immediate clinical correlation is recommended."
    else:
        analysis_text = f"The AI detected focal opacities or lobar consolidations indicative of {prediction}. Review the Grad-CAM highlight areas for precise localization."

    # 3. Warning Note (if low confidence)
    warning_html = ""
    if confidence < 0.70:
        sorted_indices = sorted(range(len(probs)), key=lambda i: probs[i], reverse=True)
        second_pred = labels[sorted_indices[1]]
        second_conf = probs[sorted_indices[1]] * 100
        warning_html = f'<div style="background-color: #FEF9E7; padding: 10px; border-left: 4px solid #F1C40F; border-radius: 4px; margin-top: 15px;"><p style="margin: 0; color: #7D6608; font-size: 14px;"><b>⚠️ Model Interpretability Note:</b> The confidence score is below 70%. The AI noted <b>{second_pred}</b> as the secondary differential diagnosis ({second_conf:.1f}%). Clinical correlation is strongly advised.</p></div>'

    # 4. Construct the HTML (CRITICAL FIX: NO INDENTATION HERE!)
    html_report = f"""<div style="background-color: #ffffff; padding: 25px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); border-top: 6px solid #2E86C1;">
<h3 style="color: #2C3E50; margin-top: 0; font-family: sans-serif;">📄 Automated Radiological Analysis</h3>
<p style="color: #7F8C8D; font-size: 13px; margin-bottom: 20px;">Generated on: {date_str}</p>
<div style="display: flex; justify-content: space-between; background-color: #F8F9F9; padding: 15px; border-radius: 6px; border: 1px solid #E5E7E9; margin-bottom: 20px;">
<div style="font-size: 14px; color: #34495E;"><b>Patient ID:</b><br>{patient_id}</div>
<div style="font-size: 14px; color: #34495E;"><b>Age:</b><br>{patient_age} Yrs</div>
<div style="font-size: 14px; color: #34495E;"><b>Gender:</b><br>{patient_gender}</div>
</div>
<div style="background-color: {bg_color}; padding: 15px; border-radius: 8px; border-left: 5px solid {theme_color}; margin-bottom: 20px;">
<h4 style="margin: 0 0 5px 0; color: #17202A; font-family: sans-serif;">Primary Finding: <span style="color: {theme_color};">{prediction}</span></h4>
<p style="margin: 0; color: #273746; font-size: 15px;">AI Confidence Score: <b>{confidence * 100:.2f}%</b></p>
</div>
<h4 style="color: #2C3E50; margin-bottom: 5px; font-family: sans-serif;">Clinical Context & Analysis:</h4>
<p style="color: #34495E; line-height: 1.6; font-size: 15px; margin-top: 0;">{analysis_text}</p>
{warning_html}
</div>"""
    
    # Text version for the Download button
    text_report = f"RADIOLOGICAL REPORT\nDate: {date_str}\nPatient ID: {patient_id} | Age: {patient_age} | Gender: {patient_gender}\n\nFINDING: {prediction} ({confidence*100:.2f}%)\n\nANALYSIS: {analysis_text}"
    
    return html_report, text_report

# --- MAIN DASHBOARD LOGIC ---
if uploaded_file:
    with st.spinner("🧠 Initializing Neural Network & Processing Image..."):
        files = {"file": uploaded_file.getvalue()}
        try:
            res = requests.post("http://127.0.0.1:8000/predict", files=files)
            result = res.json()
            
            prediction = result['prediction']
            confidence = result['confidence']
            probs = result['all_probs']
            labels = ["Covid", "Emphysema", "Normal", "Bacterial", "Viral", "TB"]
            
            # 2. Top Level Alerts
            if prediction == "Normal":
                st.markdown(f'<div class="alert-success">✅ <b>Clear Scan:</b> The AI predicts {prediction} with {confidence*100:.1f}% confidence.</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="alert-danger">⚠️ <b>Pathology Detected:</b> The AI predicts {prediction} with {confidence*100:.1f}% confidence.</div>', unsafe_allow_html=True)
            
            st.write("") 
            
            # 3. Image Layout
            col1, col2, col3 = st.columns([1, 1, 1.2])
            
            with col1:
                st.subheader("📥 Input Scan")
                st.image(uploaded_file, use_container_width=True)
                
            with col2:
                st.subheader("🔥 Grad-CAM")
                st.image(result["heatmap"], use_container_width=True)
                
            with col3:
                st.subheader("📊 Probabilities")
                fig, ax = plt.subplots(figsize=(6, 4))
                
                colors = ['#E74C3C' if label == prediction or (prediction.split('-')[0] in label) else '#3498DB' for label in labels]
                if prediction == "Normal": colors = ['#2ECC71' if label == "Normal" else '#3498DB' for label in labels]

                ax.bar(labels, probs, color=colors)
                plt.xticks(rotation=45)
                ax.spines['top'].set_visible(False)
                ax.spines['right'].set_visible(False)
                st.pyplot(fig)
            
            st.divider()
            
            # 4. The Beautiful HTML Report
            html_report, text_report = generate_html_report(prediction, confidence, probs, labels)
            st.markdown(html_report, unsafe_allow_html=True)
            
            # 5. Download Button
            st.write("")
            st.download_button(
                label="⬇️ Download Clinical Report (.txt)",
                data=text_report,
                file_name=f"{patient_id}_AI_Report.txt",
                mime="text/plain"
            )

        except Exception as e:
            st.error(f"⚠️ Error connecting to the AI backend: {e}")
else:
    st.info("👈 Waiting for patient data. Please upload a chest X-ray in the sidebar to begin AI analysis.")