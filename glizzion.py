import streamlit as st

import random
import time
import math
from openai import OpenAI
client=OpenAI(base_url="http://localhost:11434/v1",api_key="ollama")
st.set_page_config(page_title="Glizzion",page_icon="🌭")
questions = [
    "Name a hot dog topping",
    "Name an animal with stripes",
    "Name a country in South America",
    "Name a classic board game",
    "Name a pizza topping",
    "Name a Pixar movie",
    "Name something you find in a kitchen drawer",
]
def score(question,word):
    prompt=f"""
    Question is: {question}
    Answer is: {word}

    Score this answer for a trivia game
    0 if invalid, wrong, a full sentence, or nonesense
    10 if super obvious
    25 if common
    50 if somewhat obvious
    75 if obscure
    100 if ultra-rare/genius
    Make sure to output the number only
    """
    res=client.chat.completions.create(model="llama3.2",messages=[{"role":"user","content":prompt}])
    return int(res.choices[0].message.content.strip())



if "rank" not in st.session_state:
    st.session_state.rank="Surface Dweller"
    st.session_state.score=0
    st.session_state.question=0
    st.session_state.results={}
    st.session_state.addit=0
    st.session_state.feedback=""
    st.session_state.submitted=False
if "started" not in st.session_state:
    if st.button("Click to play the daily dive"):
        st.session_state.started=True
        st.rerun()
else:
    if st.session_state.question!=7:
        st.success(f"Score:{st.session_state.score}")
        st.write(questions[st.session_state.question])
        answer=st.text_input("answer here",key=f"input_{st.session_state.question}")
        
        if st.button("submit") and answer:
            st.session_state.submitted=True
            addedit = score(questions[st.session_state.question],answer)
            st.session_state.addit+=addedit
            st.session_state.score+=addedit
            st.session_state.feedback="Nice +" +str(st.session_state.addit)
            st.write(st.session_state.feedback)
            if addedit==0:
                st.write(":gray[Nothingburger!!]")
            elif addedit==10:
                st.write(":blue[Hot cross Bun]")
            elif addedit==25:
                st.write(":orange[frank]")
            elif addedit==50:
                st.write("Glizzie")
            elif addedit==75:
                st.write(":red[glizzmaster]")
            else:
                st.write(":orange[the one and only gliz]")
            st.session_state.addit=0
            if st.session_state.score<=50:
                st.session_state.rank="Surface Dweller"
            else:
                if st.session_state.score<=100:
                    st.session_state.rank="Diver"
                else:
                    if st.session_state.score<=150:
                        st.session_state.rank="Professional"
                    else:
                        if st.session_state.score<=300:
                            st.session_state.rank="Submarine"
                        else:
                            if st.session_state.score<=6000:
                                st.session_state.rank="Best Glizz"
            
            st.session_state.results[st.session_state.question]={"points":addedit,"answer":answer}
            st.session_state.question+=1
            st.session_state.feedback=""
            time.sleep(3)
            if st.session_state.submitted:
                st.session_state.submitted=False
                st.rerun()
    else:
        st.success("fiinished")
        with st.container():
            st.header(st.session_state.score)
        





