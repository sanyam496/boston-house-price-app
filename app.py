# import streamlit as st
# import pickle
# import numpy as np

# # Load the model
# model = pickle.load(open("model LR.pkl", "rb"))

# st.title("Boston House Price Prediction")

# st.write("Enter house details below")

# CRIM = st.number_input("CRIM")
# ZN = st.number_input("ZN")
# INDUS = st.number_input("INDUS")
# CHAS = st.number_input("CHAS")
# NOX = st.number_input("NOX")
# RM = st.number_input("RM")
# AGE = st.number_input("AGE")
# DIS = st.number_input("DIS")
# RAD = st.number_input("RAD")
# TAX = st.number_input("TAX")
# PTRATIO = st.number_input("PTRATIO")
# B = st.number_input("B")
# LSTAT = st.number_input("LSTAT")

# if st.button("Predict Price"):

#     features = np.array([[CRIM,ZN,INDUS,CHAS,NOX,RM,AGE,DIS,RAD,TAX,PTRATIO,B,LSTAT]])

#     prediction = model.predict(features)

#     st.success(f"Predicted Price: {prediction[0]}")
import streamlit as st
import pickle
import numpy as np

st.set_page_config(page_title="House Price Predictor")

st.title("Boston House Price Prediction App")

model = pickle.load(open("model LR.pkl","rb"))

CRIM = st.number_input("CRIM")
ZN = st.number_input("ZN")
INDUS = st.number_input("INDUS")
CHAS = st.number_input("CHAS")
NOX = st.number_input("NOX")
RM = st.number_input("RM")
AGE = st.number_input("AGE")
DIS = st.number_input("DIS")
RAD = st.number_input("RAD")
TAX = st.number_input("TAX")
PTRATIO = st.number_input("PTRATIO")
B = st.number_input("B")
LSTAT = st.number_input("LSTAT")

if st.button("Predict Price"):

    features = np.array([[CRIM,ZN,INDUS,CHAS,NOX,RM,AGE,DIS,RAD,TAX,PTRATIO,B,LSTAT]])

    prediction = model.predict(features)

    st.success(f"Predicted Price: {prediction[0]}")