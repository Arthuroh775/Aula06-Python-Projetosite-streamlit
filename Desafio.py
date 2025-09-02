# Criar um aplicativo interativo no Streamlit que permita ao usuário registrar suas horas de estudo,
# número de pausas e tipo de atividade, exibindo métricas, mensagens personalizadas e dicas de
# estudo.

# Você deverá desenvolver um Painel de Estudos utilizando apenas a biblioteca Streamlit. O painel
# deve:

# Permitir que o usuário registre:

# Quantas horas estudou no dia (slider)

# Quantas pausas fez (slider)

# O tipo de atividade realizada (selectbox: Leitura, Exercícios ou Revisão)

# Exibir métricas simples com os valores informados.

# Mostrar mensagens personalizadas em três colunas, avaliando:

# Se o tempo de estudo foi suficiente

# Se fez pausas adequadas

# Qual atividade está sendo realizada

# Ter um expander com dicas de estudo que o usuário pode abrir para ler recomendações.

# Incluir um rodapé.

import streamlit as st 

st.set_page_config(
    page_title= "Painel de Estudos ",
    page_icon= " 📚",
    layout= "wide"
)

st.title("Registro de estudo ")
st.subheader("Registre e visualize o planejamento de seus estudos ")

st.sidebar.header("Seus Estudos e Dados ")
horas_estudo= st.sidebar.slider("Horas de Estudos ",0,12,15)
intervalos = st.sidebar.slider("Descanso em horas ",0,12,15)

tipo_estudo = st.sidebar.selectbox("Método de estudo",["Leitura","Exercícios","Revisão","Dormindo","Calado","Mãe (Obrigado)"])

st.metric("Tempo de estudo", f"{horas_estudo} horas ")
st.metric("Descanso",f"{intervalos} Horas")
st.metric("Método de Estudo",f"{tipo_estudo}")

col1,col2,col3= st.columns(3)

with col1: 
    st.header("Relátório tempo de estudo")
    st.write("Ótimo, você está evoluindo ! " if horas_estudo >= 5 else "Vai estudar Vagabundo")

with col2 : 
    st.header ("Relatório Tempo de Estudo")
    st.write("Que TOP, é importante descansar" if intervalos >= 3 else "Vai descansar")
with col3: 
    st.header("Estudos")
    st.write("Parabéns" if tipo_estudo != "Mãe(obrigado)" else "Repense sobre seu destino")

with st.expander("Dicas Importantes"):
    st.write(" - Faça provas anteriores")
    st.write(" - Durma bem de noite")
    st.write(" - Planeje bem seus estudos")
    st.write(" - Tente ler mais livros")

st.markdown("---")
st.markdown("Projeto com streamlit ")

def set_theme(theme):
    if theme == "Claro":
        return {
            "primary_color": "#0066cc",
            "background_color": "#ffffff",
            "secondary_background_color": "#f0f2f6",
            "text_color": "#000000"
        }
    elif theme == "Escuro":
        return {
            "primary_color": "#1DB954",
            "background_color": "#000000",
            "secondary_background_color": "#121212",
            "text_color": "#ffffff"
        }

# ---------------------------
# Barra lateral: configurações
# ---------------------------
st.sidebar.title("⚙️ Configurações")
tema_escolhido = st.sidebar.radio("Escolha o tema:", ["Claro", "Escuro"])

# Aplicar tema
cores = set_theme(tema_escolhido)

# ---------------------------
# Estilos customizados com HTML/CSS
# ---------------------------
st.markdown(f"""
    <style>
    .main {{
        background-color: {cores['background_color']};
        color: {cores['text_color']};
    }}
    .stApp {{
        background-color: {cores['background_color']};
    }}
    </style>
""", unsafe_allow_html=True)

# ---------------------------
# Conteúdo do app
# ---------------------------
st.title("🌐 Meu Site com Tema Personalizado")
st.markdown(f"<h3 style='color: {cores['text_color']};'>Tema atual: {tema_escolhido}</h3>", unsafe_allow_html=True)

st.write("Este é um exemplo de site com tema dinâmico controlado via Python.")
st.button("Botão de exemplo")
