import streamlit as st

# Add a centered heading for the team section
st.markdown("<h1 style='text-align: center;'>Meet Our Team</h1>", unsafe_allow_html=True)
st.markdown("<br><br>", unsafe_allow_html=True)

# Create a single row with four columns
col1, col2, col3, col4 = st.columns([1, 1, 1, 1])

# Team Member 1 
with col1:
    st.image("D:\\ML-Pro\\ML-Pro\\stock_analysis\\assets\\Chetana.jpeg", caption="Chetana", width=150)

# Team Member 2 
with col2:
    st.image("D:\\ML-Pro\\ML-Pro\\stock_analysis\\assets\\nikita.jpeg", caption="Nikita", width=150)

# Team Member 3 
with col3:
    st.image("D:\\ML-Pro\\ML-Pro\\stock_analysis\\assets\\Leena.jpeg", caption="Leena", width=150)

# Team Member 4 
with col4:
    st.image("D:\\ML-Pro\\ML-Pro\\stock_analysis\\assets\\Aastha.jpeg", caption="Aastha", width=150)
