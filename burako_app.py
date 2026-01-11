import streamlit as st

st.title("Burako - Contador de Puntos")

# Inicializar el estado del juego
if "puntos_totales" not in st.session_state:
    st.session_state.puntos_totales = [0, 0]
    st.session_state.mano = 1
    st.session_state.historial = []

def jugar_mano():
    termino = st.radio("Quién terminó la mano?", ["Jugador 1", "Jugador 2"], key="termino")
    
    puras1 = st.number_input(f"Jugador 1: líneas puras (+500)", min_value=0, step=1, key=f"puras1_{st.session_state.mano}")
    impuras1 = st.number_input(f"Jugador 1: líneas impuras (+300)", min_value=0, step=1, key=f"impuras1_{st.session_state.mano}")
    puras2 = st.number_input(f"Jugador 2: líneas puras (+500)", min_value=0, step=1, key=f"puras2_{st.session_state.mano}")
    impuras2 = st.number_input(f"Jugador 2: líneas impuras (+300)", min_value=0, step=1, key=f"impuras2_{st.session_state.mano}")

    burako1 = st.checkbox("Jugador 1 hizo burako?", key=f"burako1_{st.session_state.mano}")
    burako2 = st.checkbox("Jugador 2 hizo burako?", key=f"burako2_{st.session_state.mano}")

    cartas1 = st.number_input(f"Jugador 1: puntos de cartas", min_value=0, step=1, key=f"cartas1_{st.session_state.mano}")
    cartas2 = st.number_input(f"Jugador 2: puntos de cartas", min_value=0, step=1, key=f"cartas2_{st.session_state.mano}")

    if st.button("Calcular puntos de la mano"):
        puntos_mano = [0, 0]

        # Quién terminó la mano
        if termino == "Jugador 1":
            puntos_mano[0] += 100
        else:
            puntos_mano[1] += 100

        # Líneas
        puntos_mano[0] += puras1*500 + impuras1*300
        puntos_mano[1] += puras2*500 + impuras2*300

        # Burako
        if not burako1:
            puntos_mano[0] -= 300
        if not burako2:
            puntos_mano[1] -= 300

        # Cartas
        puntos_mano[0] += cartas1
        puntos_mano[1] += cartas2

        # Actualizar puntaje total
        st.session_state.puntos_totales[0] += puntos_mano[0]
        st.session_state.puntos_totales[1] += puntos_mano[1]

        # Guardar historial
        st.session_state.historial.append({
            "mano": st.session_state.mano,
            "puntos_mano": puntos_mano.copy(),
            "puntos_totales": st.session_state.puntos_totales.copy()
        })

        st.session_state.mano += 1

# Ejecutar la mano
jugar_mano()

# Mostrar historial
if st.session_state.historial:
    st.subheader("Historial de manos")
    for h in st.session_state.historial:
        st.write(f"Mano {h['mano']}: Jugador 1 = {h['puntos_mano'][0]}, Jugador 2 = {h['puntos_mano'][1]} | Totales: {h['puntos_totales'][0]} - {h['puntos_totales'][1]}")

# Revisar si alguien ganó
if max(st.session_state.puntos_totales) >= 3000:
    ganador = 1 if st.session_state.puntos_totales[0] >= 3000 else 2
    st.success(f"¡Jugador {ganador} gana con {st.session_state.puntos_totales[ganador-1]} puntos!")
