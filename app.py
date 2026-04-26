import streamlit as st
import random
import time
import matplotlib.pyplot as plt

st.set_page_config(page_title="Chennai Traffic AI", layout="centered")

st.title("🚦 Namma Traffic AI")
st.subheader("Smart Traffic Signal using AI")

# ---------------- INIT ---------------- #
if "ns" not in st.session_state:
    st.session_state.ns = random.randint(20, 50)
    st.session_state.ew = random.randint(20, 50)

# ---------------- FUNCTION ---------------- #
def step():
    if st.session_state.ns > st.session_state.ew:
        st.session_state.ns = max(0, st.session_state.ns - random.randint(5, 10))
        st.session_state.ew += random.randint(2, 6)
        return "NS"
    else:
        st.session_state.ew = max(0, st.session_state.ew - random.randint(5, 10))
        st.session_state.ns += random.randint(2, 6)
        return "EW"

# ---------------- UI ---------------- #
col1, col2 = st.columns(2)

with col1:
    st.metric("🚗 NS Traffic", st.session_state.ns)

with col2:
    st.metric("🚗 EW Traffic", st.session_state.ew)

# ---------------- BUTTON ---------------- #
if st.button("▶ Start Simulation"):
    ns_values = []
    ew_values = []

    chart = st.empty()
    status = st.empty()

    for i in range(15):
        action = step()

        ns_values.append(st.session_state.ns)
        ew_values.append(st.session_state.ew)

        # Traffic Light Display
        if action == "NS":
            status.success("🚦 NS GREEN | EW RED")
        else:
            status.error("🚦 EW GREEN | NS RED")

        # Live Graph
        fig, ax = plt.subplots()
        ax.plot(ns_values, label="NS Traffic")
        ax.plot(ew_values, label="EW Traffic")
        ax.legend()
        ax.set_title("Live Traffic Flow")

        chart.pyplot(fig)

        time.sleep(0.7)

    st.success("✅ Simulation Completed!")

# ---------------- RESET ---------------- #
if st.button("🔄 Reset"):
    st.session_state.ns = random.randint(20, 50)
    st.session_state.ew = random.randint(20, 50)
    st.experimental_rerun()