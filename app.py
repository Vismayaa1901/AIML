import streamlit as st
from agent import generate_itinerary

st.set_page_config(page_title="AI Travel Planner")

st.title("🌍 AI-Based Travel Planning Agent")

user_input = st.text_area(
    "Enter your travel request 👇",
    placeholder="Example: Plan a 4-day budget trip to Jaipur focusing on history and food"
)

if st.button("Generate Travel Itinerary"):
    if user_input.strip() == "":
        st.warning("Please enter a travel request.")
    else:
        with st.spinner("AI is planning your trip..."):
            result = generate_itinerary(user_input)
            st.success("Your Travel Plan is Ready ✨")
            st.write(result)
