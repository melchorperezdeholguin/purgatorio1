import streamlit as st

st.set_page_config(
    page_title="🔥 Purgatorio en la Biblia",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown(
    """
    <style>
    .stApp {
        background-color: #fdfbf7;
    }
    h1, h2, h3, h4 {
        color: #6b21a8 !important;
    }
    .titulo-principal {
        text-align: center;
        color: #4a00e0;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    .subtitulo {
        text-align: center;
        color: #8e2de2;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    .caja-espiritual {
        background: linear-gradient(135deg, #8e2de2 0%, #4a00e0 100%);
        padding: 25px;
        border-radius: 12px;
        color: white;
        margin: 1rem 0;
        text-align: center;
        font-size: 1.1rem;
    }
    .texto-dorado {
        color: #d4af37;
        font-weight: 600;
    }
    .mito {
        background-color: #fce7f3;
        border-left: 5px solid #d4af37;
        padding: 12px;
        margin: 8px 0;
        border-radius: 4px;
    }
    .realidad {
        background-color: #e6f7ff;
        border-left: 5px solid #6b21a8;
        padding: 12px;
        margin: 8px 0;
        border-radius: 4px;
    }
    .reflexion-final {
        text-align: center;
        padding: 20px;
        background-color: #fff3e0;
        border-radius: 10px;
        margin-top: 2rem;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown('<h1 class="titulo-principal">🔥 Purgatorio en la Biblia</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitulo">Una guía educativa y visual sobre la purificación antes de entrar al cielo ✨</p>', unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs([
    "Mitos y Realidad",
    "El Pecado y sus Efectos",
    "Jesús lo mencionó",
    "Pablo lo explicó"
])

with tab1:
    st.markdown("## 🕯️ Mitos y Realidad del Purgatorio")
    st.markdown("### ❌ Lo que NO es el Purgatorio (Mitos)")
    st.markdown('<div class="mito">No es un tercer lugar final (cielo/infierno/purgatorio).</div>', unsafe_allow_html=True)
    st.markdown('<div class="mito">No es una "sala de espera".</div>', unsafe_allow_html=True)
    st.markdown("### ✅ Lo que SÍ es el Purgatorio (Realidad)")
    st.markdown('<div class="realidad">Es la purificación de una persona justificada antes de entrar al cielo.</div>', unsafe_allow_html=True)

with tab2:
    st.markdown("## ⚖️ El Pecado y sus Efectos")
    st.markdown("El pecado trae dos tipos de pena:")
    st.markdown("### 🔴 Pena Eterna")
    st.markdown("Es la separación definitiva de Dios. **Romanos 6:23**: _«Porque la paga del pecado es la muerte...»_")
    st.markdown("### 🟡 Pena Temporal")
    st.markdown("Es la necesidad de purificación y reparación aunque el pecado ya esté perdonado. **Colosenses 1:24**: _«...completo lo que falta a las tribulaciones de Cristo...»_")
    st.markdown("### 💡 Enseñanza clave")
    st.markdown("Jesús pagó la **pena eterna** en la cruz, pero la justicia divina exige que se purifique la **pena temporal** antes de entrar a la presencia de Dios.")
    
    with st.expander("Ver las citas bíblicas"):
        st.markdown("**Romanos 6:23** — Porque la paga del pecado es la muerte, pero la dádiva gratuita de Dios es la vida eterna en Cristo Jesús nuestro Señor.")
        st.markdown("**Colosenses 1:24** — Ahora me regocijo en los sufrimientos por ustedes, y en mi carne completo lo que falta a las tribulaciones de Cristo, por su cuerpo, que es la iglesia.")

with tab3:
    st.markdown("## 📖 Jesús lo mencionó")
    st.markdown("### Mateo 5:25-26")
    st.markdown('<div class="caja-espiritual">"No saldrás de allí hasta que pagues el último centavo."</div>', unsafe_allow_html=True)
    st.markdown("### Explicación teológica")
    st.markdown("Jesús habla de una realidad temporal de pago y purificación. **El purgatorio no es el infierno**, porque del infierno no se sale; es un lugar temporal donde se paga lo último para poder entrar al cielo.")

with tab4:
    st.markdown("## ✍️ Pablo lo explicó")
    st.markdown("### 1 Corintios 3:11-15")
    st.markdown('<div class="caja-espiritual">La obra de cada uno pasará por fuego... "Sufrirá pérdida, pero él se salvará, aunque así como por fuego."</div>', unsafe_allow_html=True)
    st.markdown("### Explicación teológica")
    st.markdown("Pablo enseña que las obras de los fieles serán probadas por el fuego. Si alguien construye sobre el fundamento de Cristo, pero su obra es imperfecta, sufrirá pérdida, **pero se salvará** — una imagen clara de purificación posterior a la salvación.")

st.divider()
st.markdown('<div class="reflexion-final">', unsafe_allow_html=True)
st.markdown("### 🕯️ Invitación a la reflexión")
if st.button("Encender una vela de oración 🕯️"):
    st.success("Tu intención ha sido elevada en oración. Que el Señor te conceda paz y misericordia.")
st.markdown("Que esta reflexión te acerque al misericordioso amor de Dios y al deseo de vivir en santidad.")
st.markdown('</div>', unsafe_allow_html=True)
