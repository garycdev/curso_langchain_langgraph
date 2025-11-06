from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema import AIMessage, HumanMessage, SystemMessage
import streamlit as st

from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Chatbot", page_icon=":D")
st.title(":D Chatbot langchain")
st.markdown("Pon tu mensaje abajo we")

with st.sidebar:
    st.header("Configuración")
    temperature = st.slider("Temperature", 0.0, 1.0, 0.5, 0.1)
    model_name = st.selectbox("Modelo", ["gemini-2.5-flash"])

    # Recrear modelo
    chat_model = ChatGoogleGenerativeAI(model=model_name, temperature=temperature)

# Historial de mensajes
if "mensajes" not in st.session_state:
    st.session_state.mensajes = []

# Mostrar mensajes previos en la interfaz
for msg in st.session_state.mensajes:
    if isinstance(msg, SystemMessage):
        # No muestra
        continue

    role = "assistant" if isinstance(msg, AIMessage) else "user"
    with st.chat_message(role):
        st.markdown(msg.content)

# Texto input chat
pregunta = st.chat_input("Escribe tu mensaje")

if pregunta:
    # Motrar el mensaje en pantalla
    with st.chat_message("user"):
        st.markdown(pregunta)

    # Guardar en state
    st.session_state.mensajes.append(HumanMessage(content=pregunta))

    # Respuesta desde modelo llm
    respuesta = chat_model.invoke(st.session_state.mensajes)

    # Mostrar
    with st.chat_message("assistant"):
        st.markdown(respuesta.content)

    st.session_state.mensajes.append(respuesta)
