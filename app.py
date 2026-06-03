import streamlit as st

from agents.radio_agent import radio_agent
from agents.drone_agent import drone_agent
from agents.soldier_agent import soldier_agent
from agents.weather_agent import weather_agent
from agents.orchestrator import orchestrator


def load_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


st.title("🛡️ Multi-Agent SITREP Generator")

st.write(
    "Generate a defense situation report from multiple intelligence sources."
)

if st.button("Generate SITREP"):

    with st.spinner("Analyzing intelligence sources..."):

        radio_text = load_file("data/sitrep_data/radio_intercept.txt")
        drone_text = load_file("data/sitrep_data/drone_observation_log.txt")
        soldier_text = load_file("data/sitrep_data/soldier_field_report.txt")
        weather_text = load_file("data/sitrep_data/weather_report.txt")

        radio_result = radio_agent(radio_text)
        drone_result = drone_agent(drone_text)
        soldier_result = soldier_agent(soldier_text)
        weather_result = weather_agent(weather_text)

        sitrep = orchestrator(
            radio_result,
            drone_result,
            soldier_result,
            weather_result
        )

    st.success("SITREP Generated")

    st.subheader("📻 Radio Intelligence")
    st.write(radio_result)

    st.subheader("🚁 Drone Intelligence")
    st.write(drone_result)

    st.subheader("🪖 Soldier Intelligence")
    st.write(soldier_result)

    st.subheader("🌦 Weather Intelligence")
    st.write(weather_result)

    st.subheader("⭐ Final SITREP")
    st.markdown(sitrep)