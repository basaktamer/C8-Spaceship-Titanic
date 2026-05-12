import streamlit as st
import pandas as pd
import joblib
import numpy as np

# 1. Page Configuration
st.set_page_config(page_title="Spaceship Titanic Predictor", page_icon="🚀")

# 2. Load Model
@st.cache_resource
def load_model():
    try:
        model = joblib.load("spaceship_titanic_model.pkl")
        return model
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None

model = load_model()

# 3. MAPPING DICTIONARIES (Based on standard encoding)
# If your model used different numbers, you might need to swap the 0, 1, 2 values below.
planet_map = {"Earth": 0, "Europa": 1, "Mars": 2}
dest_map = {"55 Cancri e": 0, "PSO J318.5-22": 1, "TRAPPIST-1e": 2}
deck_map = {"A": 0, "B": 1, "C": 2, "D": 3, "E": 4, "F": 5, "G": 6, "T": 7}
side_map = {"P": 0, "S": 1}
bool_map = {True: 1, False: 0}

# 4. App Header
st.title("🚀 Spaceship Titanic Predictor")
st.divider()

# 5. User Input Form
with st.form("prediction_form"):
    col1, col2 = st.columns(2)

    with col1:
        home_planet = st.selectbox("Home Planet", list(planet_map.keys()))
        cryosleep = st.selectbox("In CryoSleep?", [True, False])
        destination = st.selectbox("Destination", list(dest_map.keys()))
        age = st.slider("Age", 0, 100, 25)
        vip = st.selectbox("Is VIP?", [True, False])

    with col2:
        deck = st.selectbox("Cabin Deck", list(deck_map.keys()))
        side = st.selectbox("Cabin Side", list(side_map.keys()))
        room_service = st.number_input("Room Service ($)", min_value=0.0, value=0.0)
        food_court = st.number_input("Food Court ($)", min_value=0.0, value=0.0)
        shopping_mall = st.number_input("Shopping Mall ($)", min_value=0.0, value=0.0)
        spa = st.number_input("Spa ($)", min_value=0.0, value=0.0)
        vr_deck = st.number_input("VR Deck ($)", min_value=0.0, value=0.0)

    submit_button = st.form_submit_button("Run Prediction")

# 6. Prediction Logic
if submit_button:
    if model is not None:
        try:
            # Calculate TotalSpending
            total_spending = room_service + food_court + shopping_mall + spa + vr_deck

            # Create the dictionary and APPLY MAPPING (Word -> Number)
            input_dict = {
                'HomePlanet': planet_map[home_planet],
                'CryoSleep': bool_map[cryosleep],
                'Destination': dest_map[destination],
                'Age': age,
                'VIP': bool_map[vip],
                'RoomService': room_service,
                'FoodCourt': food_court,
                'ShoppingMall': shopping_mall,
                'Spa': spa,
                'VRDeck': vr_deck,
                'TotalSpending': total_spending,
                'Deck': deck_map[deck],
                'Num': 0, 
                'Side': side_map[side]
            }
            
            df = pd.DataFrame([input_dict])

            # Ensure exact order as required by model
            feature_order = [
                'HomePlanet', 'CryoSleep', 'Destination', 'Age', 'VIP', 
                'RoomService', 'FoodCourt', 'ShoppingMall', 'Spa', 'VRDeck', 
                'TotalSpending', 'Deck', 'Num', 'Side'
            ]
            
            input_df = df[feature_order]

            # Generate Prediction
            prediction = model.predict(input_df)
            
            st.divider()
            if prediction[0] == 1:
                st.success("✨ **Result: Passenger was TRANSPORTED!**")
                st.balloons()
            else:
                st.warning("🛸 **Result: Passenger is SAFE.**")

        except Exception as e:
            st.error(f"Encoding/Mapping Error: {e}")
            st.info("This usually happens if the model expects different numeric values for categories.")
    else:
        st.error("Model file not found.")

st.sidebar.info("Basak Tamer - Spaceship Titanic Project")