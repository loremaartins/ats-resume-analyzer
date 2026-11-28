import streamlit as st
from analyzer import extract_text_from_pdf, calculate_match

st.set_page_config(page_title="ATS Resume Analyzer", page_icon="📄", layout="wide")

# Cabeçalho
st.title("📄 ATS Resume vs. Job Analyzer")
st.markdown("Compare seu currículo em PDF com a descrição da vaga para descobrir sua taxa de compatibilidade e otimizar suas chances.")
st.divider()

# Divisão em duas colunas para entrada de dados
col1, col2 = st.columns([1.2, 1], gap="large")

with col1:
    job_description = st.text_area(
        "1. Cole aqui a descrição da vaga:", 
        height=250, 
        placeholder="Ex: Requisitos, responsabilidades, ferramentas e habilidades desejadas..."
    )

with col2:
    uploaded_file = st.file_uploader("2. Envie seu currículo (PDF):", type=["pdf"])
    st.info("💡 **Dica:** Use um PDF gerado diretamente de editores de texto (Word, Google Docs, Canva) para garantir que o texto seja extraído corretamente.")

# Botão centralizado/destacado
analyze_btn = st.button("🚀 Analisar Compatibilidade", type="primary", use_container_width=True)

if analyze_btn:
    if not job_description.strip():
        st.warning("⚠️ Por favor, cole a descrição da vaga primeiro.")
    elif uploaded_file is None:
        st.warning("⚠️ Por favor, envie um arquivo PDF.")
    else:
        with st.spinner("Analisando currículo..."):
            resume_text = extract_text_from_pdf(uploaded_file)
            
            # Validação caso o PDF seja uma imagem escaneada sem texto
            if not resume_text or not resume_text.strip():
                st.error("❌ Não foi possível extrair texto deste PDF. Verifique se o arquivo não é uma imagem escaneada.")
                st.stop()
                
            result = calculate_match(resume_text, job_description)

        st.divider()
        st.header("📊 Resultado da Análise")

        score = min(int(result["score"]), 100)
        missing = result.get("missing_keywords", [])

        # Métricas em destaque
        m1, m2 = st.columns(2)
        m1.metric(label="Taxa de Compatibilidade", value=f"{score}%")
        m2.metric(label="Palavras-chave Ausentes", value=len(missing))

        st.progress(score)

        # Feedback visual baseado na nota
        if score >= 75:
            st.success("🎉 Excelente aderência! Seu currículo está bem alinhado com os requisitos da vaga.")
        elif score >= 50:
            st.warning("⚡ Boa base, mas vale adicionar algumas palavras-chave importantes abaixo para passar nos filtros.")
        else:
            st.error("🎯 Baixa compatibilidade. Considere adaptar seu resumo e experiências usando os termos da vaga.")

        # Exibição das palavras ausentes
        if missing:
            st.subheader("🔍 Palavras-chave da vaga ausentes no currículo:")
            st.write(", ".join(f"`{word}`" for word in missing))
        else:
            st.success("Todas as principais palavras-chave da vaga foram encontradas!")

        # Opção de baixar relatório em texto
        report_text = (
            f"RELATÓRIO ATS RESUME ANALYZER\n"
            f"Arquivo: {uploaded_file.name}\n"
            f"Compatibilidade: {score}%\n\n"
            f"Palavras-chave ausentes ({len(missing)}):\n"
            + (", ".join(missing) if missing else "Nenhuma")
        )
        
        st.download_button(
            label="📥 Baixar Relatório (.txt)",
            data=report_text,
            file_name="relatorio_ats.txt",
            mime="text/plain"
        )
