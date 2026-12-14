import streamlit as st
import plotly.express as px
from backend import get_data

# Add title, text input, slider, selectbox, and subheader
st.title("Weather Forecast for the Next Days")
place = st.text_input("Place: ")
days = st.slider("Forecast Days", min_value=1, max_value=5,
                 help="Select the number of forecasted days")
option = st.selectbox("Select data to view",
                      ("Temperature", "Sky"))
st.subheader(f"{option} for the next {days} days in {place}")

if place:
    # Get the temperature/sky data
    try:
        filtered_data = get_data(place, days)

        if option == "Temperature":
            temperatures = [item["main"]["temp"] for item in filtered_data]
            dates = [item["dt_txt"] for item in filtered_data]
            # Create a temperature plot
            figure = px.line(x=dates, y=temperatures, labels={"x": "Date", "y": "Temperature (C)"})
            st.plotly_chart(figure)

        if option == "Sky":
            images = {"Clear": "images/clear.png", "Clouds": "images/cloud.png",
                      "Rain": "images/rain.png", "Snow": "images/snow.png"}
            sky_conditions = [item["weather"][0]["main"] for item in filtered_data]
            # Mist, Fog, Haze, Drizzle etc. have no own picture, so show clouds
            image_paths = [images.get(condition, "images/cloud.png")
                           for condition in sky_conditions]
            st.image(image_paths, width=115)
    except ValueError as error:
        if str(error) == "city not found":
            st.write("That place does not exist.")
        else:
            st.write(f"Could not get the forecast: {error}")