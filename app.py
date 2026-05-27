import streamlit as st           

#------------------------------------- SIDEBAR

st.sidebar.title("Anacar - Aluguel de Carros")

carros = {"Civic G10", "BMW", "Lamborghini","Corola", "Jetta","Golf"}
carro = st.sidebar.selectbox("opções de carro", carros)

#------------------------------------ BODY
st.title("Anacar - Aluguel de Carros")
st.image(f"{carro}.png")
st.write(f"Você alugou o {carro}")

dias = st.text_input(f"Por quantos dias você quer alugar o {carro}?")
km = st.text_input(f"Quantos km você rodou com o {carro}?")

if carro == "Civic G10":
    diaria = 350

elif carro == "BMW":
    diaria = 600

elif carro == "Lamborghini":
    diaria = 5.000

elif carro == "Corola":
    diaria = 450

elif carro == "Jetta":
    diaria = 500

elif carro == "Golf":
    diaria = 150


if st.button("Calcular"):
    dias = int(dias)
    km = float(km)

    total = (dias * diaria) + (km * 0.15)

    st.warning(f"O total do aluguel a se pagar é R${total}.")