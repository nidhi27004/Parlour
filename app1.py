import streamlit as st
import pickle
import numpy as np
import pandas as pd
model = pickle.load(open("parlour_model.pkl", "rb"))
st.title("Riya's Beauty Parlour")
st.set_page_config(layout="wide")
Service=st.sidebar.selectbox("Service",["Home","Haircut","Eyebrows","Facial","Makeup","Contact Us"])
if Service == "Home":
    st.subheader("Turn Your Face & Mind Clorious")
    st.write("""
             Riya's Beauty Parlour Provide Best Service in Best Rate....""")
    st.image("salon1.png")
    st.header("🧾Content List")
    data={
        "Service":["Haircut","Eyebrows","Facial","Makeup"],
        "A":["Simple Haircut","Simple Eyebrows","Golden Facial","Simple Makeup"],
        "B":["Three Step Haircut","With Point Eyebrows","Silver Facial","Bridal Makeup"],
        "price":[50,30,200,500]
        }
    df=pd.DataFrame(data)
    st.table(df)
    st.success("Book your stay today and get 10% offyour first booking")
    

elif Service == "Haircut":
    st.subheader("Hair Section")
    st.write("""
             Our committed and competent team is here to help keep your Hair""")
    col1, col2=st.columns(2)
    with col1:
        st.image("hair.webp",width=400)
        st.write("""Simple  Haircut""")
        st.success("Price Rs.... 200")
    with col2:
        st.image("hairc.webp",width=400)
        st.write("""Three Step Haircut""")
        st.success("Price Rs.... 100")
    
elif Service == "Eyebrows":
    st.subheader("Eyebrow Section")
    st.write("""
            Riya's beauty parlour focuses on shape, size, color, and 
            texture, and they play a significant role in expressing 
            emotions and personality traits of your eyes""")
    col1,col2=st.columns(2)
    with col1:
        st.image("eyebr.webp",width=400)
        st.write("""Simple  Eyebrow""")
        st.success("Price Rs.... 50")
    with col2:
        st.image("eyeb.webp",width=400)
        st.write("""With Point Eyebrow""")
        st.success("Price Rs.... 100")
    
elif Service == "Facial":
    st.subheader("Facial Section")
    st.write("""
            Riya's beauty parlour provides skincare treatment performed by 
             licensed professionals, such as aestheticians, that typically
             includes a combination of cleansing, exfoliation, extraction, massage, and hydration""")
    col1,col2=st.columns(2)
    with col1:
        st.image("fa.webp",width=400)
        st.write("""Golden Facial""")
        st.success("Price Rs.... 200")
    with col2:
        st.image("fac.webp",width=400)
        st.write("""Silver Facial""")
        st.success("Price Rs.... 300")
     

elif Service == "Makeup":
    st.subheader("Makeup Section")
    st.write("""
            Riya's beauty parlour provides all cosmetics process""")
    col1,col2=st.columns(2)
    with col1:
        st.image("me.webp",width=400)
        st.write("""Simple Makeup""")
        st.success("Price Rs.... 500")
    with col2:
        st.image("mek.webp",width=400)
        st.write("""Bridal Makeup""")
        st.success("Price Rs.... 1000")
        
elif Service == "Contact Us":
    st.header("📞 Contact Us")
    st.write("""
            **Riya's beauty parlour**""")
    st.write("""📍Bedi Nagar , Jabalpur""")
    st.write(""" ✉️ riyasparlour@gmail.com""")
    st.write(""" ☎️ +91 8817644362""")
    st.info("We are open 24/7 for your service!")

Haircut = st.number_input("Price of Haircut")
Eyebrows = st.number_input("Price of Eyebrows")
Facial = st.number_input("Price of Facial")
Makeup = st.number_input("Price of Makeup")
if st.button("Predict"):
    features = np.array([[Haircut,Eyebrows,Facial,Makeup]])
    prediction = model.predict(features)[0]
    st.success(f"Predicted Price....Rs{prediction:,.2f}")

