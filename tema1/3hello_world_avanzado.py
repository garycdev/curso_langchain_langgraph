from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

chat = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

plantilla = PromptTemplate(
    input_variables=["nombre"],
    template="Saluda al usuario con su nombre.\nNombre del usuario: {nombre}\nAsistente:",
)

# chain = LLMChain(llm=chat, prompt=plantilla)
# resultado = chain.run(nombre="Gary")

# LCEL (LangChain Expression Languaje)
chain = plantilla | chat
resultado = chain.invoke({"nombre": "Gary"})

print(resultado.content)
