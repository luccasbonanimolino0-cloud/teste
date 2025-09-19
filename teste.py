#titulo
#input do chat
# a cada mensagem enviada:
    #mostrar a mensagem que o usuario enviou
    #enviar a mensagem para a IA responder  
    #aparecer na tela a resposta da IA

#streamlit - fronted e backend

import streamlit as st
from openai import OpenAI  # Corrigido aqui

modelo = OpenAI(api_key="sk-proj-e8CvrdKZ0C4UclR6EJK_BI-ORyKRfbecYsolWOuZjoF11DcuvikOfZkzqO6JilVPKZvIqSuvMRT3BlbkFJGK8BJA3Lb7C2S0PUa7XkzxzX3TbBF_DnnHjDxZcHINjyMqPiINpk0Ml94LYeYnHbiN_PkKbtUA_AQUI")

st.write("# Chat de IA para minha princesa") #Markdown

if "lista_mensagens" not in st.session_state:
    st.session_state["lista_mensagens"] = []

for mensagem in st.session_state["lista_mensagens"]:
    role = mensagem["role"]
    content = mensagem["content"]
    st.chat_message(role).write(content)

mensagem_usuario = st.chat_input("Escreva sua mensagem aqui")

if mensagem_usuario:
    st.chat_message("user").write(mensagem_usuario)
    mensagem = {"role": "user", "content": mensagem_usuario}
    st.session_state["lista_mensagens"].append(mensagem)
    
    resposta_modelo = modelo.chat.completions.create(
        model="gpt-4o",
        messages=st.session_state["lista_mensagens"]
    )
    resposta_ia = resposta_modelo.choices[0].message.content
