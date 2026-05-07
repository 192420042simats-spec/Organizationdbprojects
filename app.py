import streamlit as st
import pandas as pd
import mysql.connector

st.title("Organ Donation and Transplant Matching System")

conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="JAYASHREE@12345678",
    database="OrganDonationDB"
)

st.success("Database Connected Successfully")

menu = st.sidebar.selectbox(
    "Select Page",
    ["Home", "Donors", "Recipients", "Hospitals", "Transplants"]
)

if menu == "Home":
    st.write("Welcome to Organ Donation Project")

elif menu == "Donors":
    df = pd.read_sql("SELECT * FROM Donors", conn)
    st.dataframe(df)

elif menu == "Recipients":
    df = pd.read_sql("SELECT * FROM Recipients", conn)
    st.dataframe(df)

elif menu == "Hospitals":
    df = pd.read_sql("SELECT * FROM Hospitals", conn)
    st.dataframe(df)

elif menu == "Transplants":
    df = pd.read_sql("SELECT * FROM Transplants", conn)
    st.dataframe(df)