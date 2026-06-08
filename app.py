from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field
from typing import Optional,Literal,Annotated
import pickle
import pandas as pd
import numpy as np
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)
with open('preprocessor.pkl', 'rb') as f:
    preprocessor = pickle.load(f)
app=FastAPI()
#pydantic model for input data
class User_input(BaseModel):
    model_config = {"arbitrary_types_allowed": True}  # Add this line
    Gender: Annotated[str,Field(...,description='Gender',example='Male')]
    Customer_Type:Annotated[str,Field(...,description='Customer Type',example='Loyal Customer')]
    Age: Annotated[int, Field(..., gt=0, lt=120, description='age of the user')]
    Type_of_Travel: Annotated[str, Field(..., example='bussiness')]   # ✅
    Class: Annotated[str, Field(..., example='first class')]           # ✅
    Flight_Distance: Annotated[int,Field(...,gt=0,description='diatance travelled in km')]
    Inflight_wifi_service: Annotated[int,Field(...,gt=0,lt=6,description='flight wifi rating')]
    Departure_Arrival_time_convenient:Annotated[int,Field(...,gt=0,lt=6,description='rating for Departure_Arrival_time')]
    Ease_of_Online_booking: Annotated[int,Field(...,gt=0,lt=6,description='rating for Ease of Online booking')]
    Gate_location: Annotated[int,Field(...,gt=0,lt=6,description='rating for Gate location')]
    Food_and_drink: Annotated[int,Field(...,gt=0,lt=6,description='rating for Food and drink')]
    Online_boarding: Annotated[int,Field(...,gt=0,lt=6,description='rating for Online boarding')]
    Seat_comfort: Annotated[int,Field(...,gt=0,lt=6,description='rating for Seat comfort')]
    Inflight_entertainment: Annotated[int,Field(...,gt=0,lt=6,description='rating for Inflight entertainment')]
    On_board_service: Annotated[int,Field(...,gt=0,lt=6,description='rating for On-board service')]
    Leg_room_service: Annotated[int,Field(...,gt=0,lt=6,description='rating for Leg room service')]
    Baggage_handling: Annotated[int,Field(...,gt=0,lt=6,description='rating for Baggage handling')]
    Checkin_service: Annotated[int,Field(...,gt=0,lt=6,description='rating for Checkin service')]
    Inflight_service: Annotated[int,Field(...,gt=0,lt=6,description='rating for Inflight service')]
    Cleanliness: Annotated[int,Field(...,gt=0,lt=6,description='rating for Cleanliness')]
    Departure_Delay_in_Minutes: Annotated[float,Field(...,gt=0,description='departure delay in minutes')]
    Arrival_Delay_in_Minutes: Annotated[float,Field(...,gt=0,description='arrival delay in minutes')]
@app.post('/predict')
def predict(user_input: User_input):
    try:
        input_data = user_input.dict()
        input_df = pd.DataFrame([input_data])
        
        # Rename columns to match training data
        input_df.columns = [
            'gender', 'customer_type', 'age', 'type_of_travel', 'class',
            'flight_distance', 'inflight_wifi_service',
            'departure/arrival_time_convenient', 'ease_of_online_booking',
            'gate_location', 'food_and_drink', 'online_boarding',
            'seat_comfort', 'inflight_entertainment', 'on-board_service',
            'leg_room_service', 'baggage_handling', 'checkin_service',
            'inflight_service', 'cleanliness',
            'departure_delay_in_minutes', 'arrival_delay_in_minutes'
        ]
        
        input_df_preprocessed = preprocessor.transform(input_df)
        prediction = model.predict(input_df_preprocessed)
        return JSONResponse(content={"prediction": int(prediction[0])})
    except Exception as e:
        import traceback
        traceback.print_exc()
        return JSONResponse(status_code=500, content={"error": str(e)})
