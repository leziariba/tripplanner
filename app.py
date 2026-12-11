import streamlit as st


st.set_page_title("Trip Planner")
st.title("Trip Planner")
st.write("Plan your next trip.")

destination = st.text_input("Where do you want to go?")
start_date = st.date_input("Start date")
end_date = st.date_input("End date")

if st.button("Create trip"):
    if not destination:
        st.error("Enter a destination to create your trip.")
    elif end_date < start_date:
        st.error("The end date must be on or after the start date.")
    else:
        st.success(
            f"Your trip to {destination} starts on {start_date} "
            f"and ends on {end_date}."
        )
