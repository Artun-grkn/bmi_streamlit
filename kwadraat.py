import streamlit as st 
import math 

# titel
st.title("mijn eerste streamlit app")

# tekst
st.write("welkom bereken hier het kwadraat van een getal")

# slider
x = st.slider("kies een getal",0,100)

# output
st.write(f"het kwadraat van {x} is {x**2}")