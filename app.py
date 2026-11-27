import streamlit as st
from analyzer import extract_text_from_pdf, calculate_match

st.set_page_config(page_title="ATS Resume Analyzer", page_icon="📄", layout="centered")

st.title("📄 ATS Resume vs. Job Analyzer")
st.write("Compare seu currículo em PDF com a descrição da vaga para descobrir sua taxa de compatibilidade.")

job_description = st.text_area("1. Cole aqui a descrição da vaga:", height=180)
uploaded_file = st.file_uploader("2. Envie seu currículo (PDF):", type=["pdf"])

if st.button("Analisar Compatibilidade", type="primary"):
    if not job_description.strip():
        st.warning("Por favor, cole a descrição da vaga primeiro.")
    elif uploaded_file is None:
        st.warning("Por favor, envie um arquivo PDF.")
    else:
        with st.spinner("Analisando currículo..."):
            resume_text = extract_text_from_pdf(uploaded_file)
            result = calculate_match(resume_text, job_description)

        st.subheader(f"Compatibilidade: {result['score']}%")
        st.progress(min(int(result['score']), 100))

        if result["missing_keywords"]:
            st.write("### 🔍 Palavras-chave da vaga ausentes no currículo:")
            st.write(", ".join(f"`{word}`" for word in result["missing_keywords"]))
        else:
            st.success("Excelente! As principais palavras-chave da vaga já estão no seu currículo.")

