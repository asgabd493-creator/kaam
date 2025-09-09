import streamlit as st
from groq import Groq


api = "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"
st.title("Villain's chatbox")
prompt = st.text_input("Enter your Prompt:")

st.markdown('''
    <style>
         #villains-chatbox{color:red}
            

  </style>

            

   ''',unsafe_allow_html=True

)




client = Groq(
    api_key=api
)

chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content":prompt,
        }
    ],
    model="openai/gpt-oss-20b",
    stream=False,
)

st.write(chat_completion.choices[0].message.content)
