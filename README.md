# 📄 ATS Resume vs. Job Analyzer

[![Streamlit App](https://streamlit.io)](https://streamlit.app)
![Python](https://shields.io)
![Scikit-Learn](https://shields.io)

Aplicação web interativa que simula a triagem de sistemas **ATS (Applicant Tracking Systems)**, comparando o conteúdo de um currículo em PDF com a descrição de uma vaga para calcular a taxa de compatibilidade e identificar palavras-chave estratégicas.

🔗 **Acesse o aplicativo online:** [ATS Resume vs. Job Analyzer](https://streamlit.app)

---

## ✨ Funcionalidades

- **Extração de Texto de PDF:** Leitura automática do conteúdo textual do currículo enviado.
- **Cálculo de Compatibilidade (Score %):** Mede a similaridade semântica entre o currículo e os requisitos da vaga.
- **Ranqueamento de Palavras-chave (TF-IDF):** Identifica e ordena por relevância os termos técnicos mais importantes da vaga, separando-os entre **encontrados** e **ausentes**.
- **Suporte Bilíngue (PT/EN):** Filtragem inteligente de *stop words* em português e inglês, preservando siglas e tecnologias específicas (ex: `C#`, `C++`, `SQL`, `AWS`, `BI`, `Node.js`).
- **Exportação de Relatório:** Permite baixar o diagnóstico completo em formato `.txt` para facilitar ajustes no currículo.

---

## 🛠️ Tecnologias Utilizadas

- **[Python](https://python.org)** — Linguagem base do projeto
- **[Streamlit](https://streamlit.io)** — Construção da interface web interativa e deploy
- **[Scikit-Learn](https://scikit-learn.org)** — Vetorização com `TfidfVectorizer` e cálculo de `cosine_similarity`
- **[PyPDF](https://readthedocs.io)** — Extração de texto a partir de arquivos PDF

---

## 🚀 Como Executar Localmente

1. **Clone o repositório:**
   ```bash
   git clone https://github.com
   cd ats-resume-analyzer
   ```

2. **Crie e ative um ambiente virtual (opcional, mas recomendado):**
   ```bash
   python -m venv venv
   # No Windows:
   venv\Scripts\activate
   # No Linux/macOS:
   source venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Execute a aplicação:**
   ```bash
   streamlit run app.py
   ```

---

## 📂 Estrutura do Projeto

```text
ats-resume-analyzer/
├── app.py              # Interface principal e fluxo do usuário no Streamlit
├── analyzer.py         # Processamento de texto, TF-IDF e cálculo de compatibilidade
├── requirements.txt    # Dependências do projeto
└── README.md           # Documentação do repositório
```

---

## 👩‍💻 Autora

Desenvolvido por **Lorelayne Martins** — [GitHub](https://github.com)
