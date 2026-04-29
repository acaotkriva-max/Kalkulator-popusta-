import streamlit as st

# Naslov aplikacije
st.title("Kalkulator Popusta 🏷️")

# Tvoj 'input' postaje 'number_input' ili 'slider'
cena = st.number_input("Unesi cenu:", min_value=0.0, value=0.0)
popust = st.slider("Unesi popust (u procentima):", 0, 100, 20)

# Računica ostaje potpuno ista!
iznos_popusta = cena * popust / 100
cenasapopustom = cena - iznos_popusta

# Tvoj 'print' postaje 'st.write' ili 'st.metric' za bolji izgled
if cena > 0:
    st.divider() # Horizontalna linija za preglednost
    st.metric(label="Finalna cena", value=f"{cenasapopustom} din")
    st.write(f"Ušteda: {iznos_popusta} din")
