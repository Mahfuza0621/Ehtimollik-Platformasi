import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import binom, poisson

# Sahifa sozlamalari
st.set_page_config(page_title="Ehtimollik Intellektual Platformasi", layout="wide")

def draw_plot(x, y, title, type='plot'):
    fig, ax = plt.subplots(figsize=(10, 4))
    if type == 'bar': ax.bar(x, y, color='skyblue', edgecolor='navy')
    elif type == 'stem': ax.stem(x, y)
    else: ax.plot(x, y, marker='o', color='purple')
    ax.set_title(title)
    st.pyplot(fig)

st.title("🎓 Ehtimollar Nazariyasi Interaktiv Platformasi")
menu = st.sidebar.selectbox("Mavzuni tanlang:", 
    ["Bosh sahifa", "Diskret miqdorlar", "Binomial taqsimot", "Puasson qonuni", "To'la ehtimol"])

if menu == "Bosh sahifa":
    st.header("Loyiha haqida")
    st.write("Ushbu platforma ehtimollar nazariyasini vizuallashtirish uchun yaratilgan.")
    st.info("Respublika miqyosidagi zamonaviy ta'lim resursi.")

elif menu == "Diskret miqdorlar":
    st.header("Diskret tasodifiy miqdorlar")
    x, p = [1, 2, 3, 4, 5], [0.1, 0.2, 0.4, 0.2, 0.1]
    col1, col2 = st.columns(2)
    col1.table({"X": x, "P": p})
    with col2: draw_plot(x, p, "Taqsimot ko'pburchagi")

elif menu == "Binomial taqsimot":
    st.header("Binomial taqsimot")
    n = st.slider("Tajribalar soni (n):", 1, 100, 20)
    p = st.slider("Ehtimollik (p):", 0.0, 1.0, 0.5)
    k = np.arange(0, n+1)
    draw_plot(k, binom.pmf(k, n, p), "Binomial taqsimot grafigi", 'bar')

elif menu == "Puasson qonuni":
    st.header("Puasson taqsimoti")
    lam = st.number_input("O'rtacha ko'rsatkich (λ):", value=5.0)
    k = np.arange(0, 25)
    draw_plot(k, poisson.pmf(k, lam), "Puasson taqsimoti grafigi", 'stem')

elif menu == "To'la ehtimol":
    st.header("To'la ehtimol formulasi")
    h1 = st.slider("P(B1) ehtimoli:", 0.0, 1.0, 0.5)
    pa_h1 = st.slider("P(A|B1) shartli ehtimol:", 0.0, 1.0, 0.8)
    pa_h2 = st.slider("P(A|B2) shartli ehtimol:", 0.0, 1.0, 0.4)
    total_p = (h1 * pa_h1) + ((1-h1) * pa_h2)
    st.success(f"Natija: P(A) = {total_p:.4f}")

st.sidebar.markdown("---")
st.sidebar.info("Muallif: Mahfuza")