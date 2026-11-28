from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity
import re

# Lista de palavras comuns em português + termos genéricos de vagas
PORTUGUESE_STOP_WORDS = {
    "a", "ao", "aos", "aquela", "aquelas", "aquele", "aqueles", "aquilo", "as", "até",
    "com", "como", "da", "das", "de", "dela", "delas", "dele", "deles", "depois", "do",
    "dos", "e", "ela", "elas", "ele", "eles", "em", "entre", "era", "eram", "essa",
    "essas", "esse", "esses", "esta", "está", "estamos", "estão", "estar", "estas",
    "estava", "estavam", "este", "esteja", "estejam", "estejamos", "estes", "esteve",
    "estive", "estivemos", "estiver", "estivera", "estiveram", "estivéramos", "estiverem",
    "estivermos", "estivesse", "estivessem", "estivéssemos", "estou", "eu", "foi", "fomos",
    "for", "fora", "foram", "fôramos", "forem", "formos", "fosse", "fossem", "fôssemos",
    "fui", "há", "haja", "hajam", "hajamos", "hão", "havemos", "haver", "hei", "houve",
    "houvemos", "houver", "houvera", "houveram", "houvéramos", "houverão", "houverei",
    "houverem", "houveremos", "houveria", "houveriam", "houveríamos", "houvermos",
    "houvesse", "houvessem", "houvéssemos", "isso", "isto", "já", "lhe", "lhes", "mais",
    "mas", "me", "mesmo", "meu", "meus", "minha", "minhas", "muito", "na", "não", "nas",
    "nem", "no", "nos", "nós", "nossa", "nossas", "nosso", "nossos", "num", "numa", "o",
    "os", "ou", "para", "pela", "pelas", "pelo", "pelos", "per", "perante", "pode",
    "podem", "poder", "por", "porque", "portanto", "pro", "qual", "quando", "que",
    "quem", "são", "se", "seja", "sejam", "sejamos", "sem", "ser", "será", "serão",
    "serei", "seremos", "seria", "seriam", "seríamos", "seu", "seus", "só", "somos",
    "sou", "sua", "suas", "também", "te", "tem", "tém", "temos", "tenha", "tenham",
    "tenhamos", "tenho", "ter", "terá", "terão", "terei", "teremos", "teria", "teriam",
    "teríamos", "teu", "teus", "teve", "tinha", "tinham", "tínhamos", "tive", "tivemos",
    "tiver", "tivera", "tiveram", "tivéramos", "tiverem", "tivermos", "tivesse",
    "tivessem", "tivéssemos", "tu", "tua", "tuas", "um", "uma", "você", "vocês", "vos",
    # Termos genéricos de anúncios de emprego que não são habilidades técnicas
    "vaga", "vagas", "empresa", "empresas", "trabalho", "trabalhar", "equipe", "time",
    "experiência", "conhecimento", "conhecimentos", "habilidades", "requisitos",
    "desejável", "diferencial", "atividades", "responsabilidades", "benefícios",
    "atuação", "atuar", "área", "áreas", "oportunidade", "candidato", "buscamos",
    "procuramos", "sobre", "anos", "nível", "superior", "completo", "cursando"
}

COMBINED_STOP_WORDS = list(ENGLISH_STOP_WORDS.union(PORTUGUESE_STOP_WORDS))

def extract_text_from_pdf(pdf_file) -> str:
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"
    return text

def clean_text(text: str) -> str:
    text = text.lower()
    # Mantém letras, acentos, números e símbolos técnicos como +, #, . (ex: c++, c#, node.js)
    text = re.sub(r'[^a-zà-ú0-9\s+#.]', ' ', text)
    # Remove pontos isolados no final de palavras, preservando pontos internos (ex: node.js)
    text = re.sub(r'\.(?=\s|$)', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def calculate_match(resume_text: str, job_description: str) -> dict:
    clean_resume = clean_text(resume_text)
    clean_job = clean_text(job_description)

    if not clean_resume or not clean_job:
        return {"score": 0.0, "missing_keywords": [], "matched_keywords": []}

    # token_pattern personalizado para não ignorar termos como "c#", "c++", "bi", "qa", "ux"
    vectorizer = TfidfVectorizer(
        stop_words=COMBINED_STOP_WORDS,
        token_pattern=r'(?u)\b[a-zà-ú0-9][a-zà-ú0-9+#.]*\b'
    )
    
    try:
        tfidf_matrix = vectorizer.fit_transform([clean_resume, clean_job])
    except ValueError:
        return {"score": 0.0, "missing_keywords": [], "matched_keywords": []}

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    score = round(float(similarity) * 100, 2)

    # Pega os termos e seus respectivos pesos TF-IDF na vaga (linha 1 da matriz)
    feature_names = vectorizer.get_feature_names_out()
    job_tfidf_scores = tfidf_matrix[1].toarray()[0]
    resume_words = set(clean_resume.split())

    # Ordena os termos da vaga do MAIS importante para o MENOS importante
    sorted_indices = job_tfidf_scores.argsort()[::-1]

    missing_keywords = []
    matched_keywords = []

    for idx in sorted_indices:
        word = feature_names[idx]
        weight = job_tfidf_scores[idx]
        
        # Ignora termos que não aparecem na vaga ou números soltos
        if weight <= 0 or word.isdigit():
            continue

        if word in resume_words:
            matched_keywords.append(word)
        else:
            missing_keywords.append(word)

    return {
        "score": score,
        "missing_keywords": missing_keywords[:15],
        "matched_keywords": matched_keywords[:15]
    }
