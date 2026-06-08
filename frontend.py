import streamlit as st
import requests

st.set_page_config(page_title="Flight Satisfaction Predictor", page_icon="✈️", layout="centered")

st.title("✈️ Flight Satisfaction Predictor")
st.markdown("Fill in the details below to predict passenger satisfaction.")

API_URL = "https://pwffld6f-8000.inc1.devtunnels.ms/predict"

with st.form("prediction_form"):
    st.subheader("👤 Passenger Info")
    col1, col2, col3 = st.columns(3)
    with col1:
        Gender = st.selectbox("Gender", ["Male", "Female"])
    with col2:
        Customer_Type = st.selectbox("Customer Type", ["Loyal Customer", "disloyal Customer"])
    with col3:
        Age = st.number_input("Age", min_value=1, max_value=120, value=30)

    col4, col5, col6 = st.columns(3)
    with col4:
        Type_of_Travel = st.selectbox("Type of Travel", ["Business travel", "Personal Travel"])
    with col5:
        Class = st.selectbox("Class", ["Business", "Eco", "Eco Plus"])
    with col6:
        Flight_Distance = st.number_input("Flight Distance (km)", min_value=1, value=500)

    st.subheader("⭐ Service Ratings (1–5)")
    st.caption("Rate each service from 1 (worst) to 5 (best)")

    col7, col8 = st.columns(2)
    with col7:
        Inflight_wifi_service = st.slider("Inflight Wifi Service", 1, 5, 3)
        Departure_Arrival_time_convenient = st.slider("Departure/Arrival Time Convenient", 1, 5, 3)
        Ease_of_Online_booking = st.slider("Ease of Online Booking", 1, 5, 3)
        Gate_location = st.slider("Gate Location", 1, 5, 3)
        Food_and_drink = st.slider("Food and Drink", 1, 5, 3)
        Online_boarding = st.slider("Online Boarding", 1, 5, 3)
    with col8:
        Seat_comfort = st.slider("Seat Comfort", 1, 5, 3)
        Inflight_entertainment = st.slider("Inflight Entertainment", 1, 5, 3)
        On_board_service = st.slider("On-board Service", 1, 5, 3)
        Leg_room_service = st.slider("Leg Room Service", 1, 5, 3)
        Baggage_handling = st.slider("Baggage Handling", 1, 5, 3)
        Checkin_service = st.slider("Checkin Service", 1, 5, 3)

    col9, col10 = st.columns(2)
    with col9:
        Inflight_service = st.slider("Inflight Service", 1, 5, 3)
        Cleanliness = st.slider("Cleanliness", 1, 5, 3)
    with col10:
        Departure_Delay_in_Minutes = st.number_input("Departure Delay (minutes)", min_value=0, value=0)
        Arrival_Delay_in_Minutes = st.number_input("Arrival Delay (minutes)", min_value=0, value=0)

    submitted = st.form_submit_button("🔍 Predict Satisfaction", use_container_width=True)

if submitted:
    payload = {
        "Gender": Gender,
        "Customer_Type": Customer_Type,
        "Age": Age,
        "Type_of_Travel": Type_of_Travel,
        "Class": Class,
        "Flight_Distance": Flight_Distance,
        "Inflight_wifi_service": Inflight_wifi_service,
        "Departure_Arrival_time_convenient": Departure_Arrival_time_convenient,
        "Ease_of_Online_booking": Ease_of_Online_booking,
        "Gate_location": Gate_location,
        "Food_and_drink": Food_and_drink,
        "Online_boarding": Online_boarding,
        "Seat_comfort": Seat_comfort,
        "Inflight_entertainment": Inflight_entertainment,
        "On_board_service": On_board_service,
        "Leg_room_service": Leg_room_service,
        "Baggage_handling": Baggage_handling,
        "Checkin_service": Checkin_service,
        "Inflight_service": Inflight_service,
        "Cleanliness": Cleanliness,
        "Departure_Delay_in_Minutes": Departure_Delay_in_Minutes,
        "Arrival_Delay_in_Minutes": Arrival_Delay_in_Minutes
    }

    try:
        response = requests.post(API_URL, json=payload)
        if response.status_code == 200:
            result = response.json()
            prediction = result.get("prediction", -1)
            st.markdown("---")
            if prediction == 1:
                st.success("✅ Prediction: **Satisfied**")
                st.balloons()
            else:
                st.error("❌ Prediction: **Neutral or Dissatisfied**")
        else:
            st.error(f"API Error {response.status_code}: {response.text}")
    except Exception as e:
        st.error(f"Could not connect to API: {str(e)}")
        st.info("Make sure your FastAPI server is running at http://127.0.0.1:8000")