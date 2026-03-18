import streamlit as st
import random
import string
st.set_page_config(page_title="Password Tool",layout="centered")
st.title("Password Generator & Strength Checker")
length=st.slider("Password Length",4,64,12)
use_upper=st.checkbox("Uppercase",True)
use_lower=st.checkbox("Lowercase",True)
use_digits=st.checkbox("Digits",True)
use_symbols=st.checkbox("Symbols",True)
chars=""
if use_upper:chars+=string.ascii_uppercase
if use_lower:chars+=string.ascii_lowercase
if use_digits:chars+=string.digits
if use_symbols:chars+=string.punctuation
if st.button("Generate"):
    if chars:
        password="".join(random.choice(chars)for _ in range(length))
        st.code(password)
    else:
        st.warning("Select at least one option")
user_pass=st.text_input("Check Strength",type="password")
def check_strength(p):
    score=0
    if len(p)>=8:score+=1
    if any(c.isupper()for c in p):score+=1
    if any(c.islower()for c in p):score+=1
    if any(c.isdigit()for c in p):score+=1
    if any(c in string.punctuation for c in p):score+=1
    if score<=2:return "Weak"
    if score<=4:return "Moderate"
    return "Strong"
if user_pass:
    result=check_strength(user_pass)
    st.write("Strength:",result)
    if result=="Weak":st.progress(20)
    elif result=="Moderate":st.progress(60)
    else:st.progress(100)