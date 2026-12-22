import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

from calculator import horsepower, torque

TO_HP = "Horsepower from torque"
TO_TORQUE = "Torque from horsepower"

st.set_page_config(page_title="Torque and Horsepower Calculator", page_icon="⚙️")
st.title("⚙️ Torque and Horsepower Calculator")

mode = st.sidebar.radio("Calculate", [TO_HP, TO_TORQUE])
rpm = st.sidebar.number_input("Engine speed (RPM)", min_value=1, value=3000, step=100)

if mode == TO_HP:
    known = st.sidebar.number_input("Torque (ft-lb)", min_value=0.0, value=250.0, step=5.0)
    result = horsepower(known, rpm)
    st.metric("Horsepower", f"{result:.2f} HP")
    title, ylabel = f"Horsepower at a constant {known:g} ft-lb", "Horsepower (HP)"
    curve = horsepower
else:
    known = st.sidebar.number_input("Horsepower (HP)", min_value=0.0, value=150.0, step=5.0)
    result = torque(known, rpm)
    st.metric("Torque", f"{result:.2f} ft-lb")
    title, ylabel = f"Torque at a constant {known:g} HP", "Torque (ft-lb)"
    curve = torque

speeds = np.linspace(max(rpm * 0.25, 1), rpm * 2, 200)
figure, axes = plt.subplots()
axes.plot(speeds, [curve(known, speed) for speed in speeds])
axes.plot([rpm], [result], "o", label=f"{rpm} RPM")
axes.set(title=title, xlabel="Engine speed (RPM)", ylabel=ylabel)
axes.grid(True, alpha=0.4)
axes.legend()
st.pyplot(figure)
plt.close(figure)

st.subheader("Formulas")
st.latex(r"\text{HP} = \frac{\text{Torque (ft-lb)} \times \text{RPM}}{5252}")
st.latex(r"\text{Torque (ft-lb)} = \frac{\text{HP} \times 5252}{\text{RPM}}")
