import numpy as np
import streamlit as st
import pickle
from sklearn.preprocessing import LabelEncoder

# le_table=LabelEncoder()
# le_online=LabelEncoder()
# le_currency=LabelEncoder()
# le_del=LabelEncoder()

st.title("Restaurant Rating App")

# Load model
model = pickle.load(open("model (1).pkl", "rb"))

# ---------------- INPUTS ---------------- #

has_table = st.selectbox("Has Table booking", ['No', 'Yes'])
table=1 if has_table=='No' else 0

#
#


online_delivery = st.selectbox("Has Online delivery", ['No', 'Yes'])
online = 1 if online_delivery == "Yes" else 0


votes = st.slider('Votes', 0, 10934)
longitude = st.slider('Longitude', -180.0, 180.0)
latitude = st.slider('Latitude', -90.0, 90.0)
avg_cost = st.number_input('Average Cost for two')
price_range = st.selectbox("Price range", [1, 2, 3, 4])


currency = st.selectbox(
    "Currency",
    [
        "Indian Rupees",
        "Dollar",
        "Pounds",
        "Brazilian Real",
        "Rand",
        "Emirati Dirham",
        "New Zealand",
        "Turkish Lira",
        "Botswana Pula",
        "Indonesian Rupiah",
        "Qatari Rial",
        "Sri Lankan Rupee"
    ]
)

currency_map = {
    "Indian Rupees": 0,
    "Dollar": 1,
    "Pounds": 2,
    "Brazilian Real": 3,
    "Rand": 4,
    "Emirati Dirham": 5,
    "New Zealand": 6,
    "Turkish Lira": 7,
    "Botswana Pula": 8,
    "Indonesian Rupiah": 9,
    "Qatari Rial": 10,
    "Sri Lankan Rupee": 11
}

currency_encoded = currency_map[currency]


delivering_now = st.selectbox('Is delivering now', ['No', 'Yes'])
Dev = 1 if delivering_now == "Yes" else 0

# ⚠ IMPORTANT: Cuisines should match training encoding
cuisines = st.number_input("Cuisines (encoded value)")

if st.button("Predict"):
    input_data = np.array([[
        longitude,
        latitude,
        cuisines,
        avg_cost,
        currency_encoded,
        table,
        online,
        Dev,
        price_range,
        votes,
        cuisines
        ]])

    prediction = model.predict(input_data)

    st.success(f"Predicted Rating: {prediction[0]:.2f}")

