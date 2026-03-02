# Importing libraries
import re
import numpy as np 
import pandas as pd 
import streamlit as st 
import random

# Loading the data

data_path= r"C:\Preetha\Chatbot_NLP\retail_data.csv"
try:
    df=pd.read_csv(data_path)
except FileNotFoundError:
    st.error(f"Error: Data file not found at {data_path}")
    st.info("Please ensure the retail_data.csv file exists at the specified path.")
    st.stop()

# Inspecting the data
#df.info()

#Check for missing values
#print(df.isnull().sum())
# Dropping missing values
df=df.dropna()
print(df.columns)

# Check the type of Transaction_ID in DataFrame
df['Transaction_ID'] = df['Transaction_ID'].astype(str)

# Convert relevant columns to string and clean IDs
df['Transaction_ID'] = df['Transaction_ID'].astype(str)
df['Customer_ID'] = df['Customer_ID'].astype(str).str.strip().str.replace(r'\.0$', '', regex=True)


# defining function for preprocessing data
def preprocess_text(text):
    text=text.lower()
    text = re.sub(r'\d+', '', text)  # Remove numbers
    text = re.sub(r'[^\w\s]', '', text)  # Remove punctuation
    return text


# Applying the preprocessing to relevant columns
df['Product_Brand']=df['Product_Brand'].apply(preprocess_text)    
df['Product_Type']=df['Product_Type'].apply(preprocess_text)    
df['Feedback']=df['Feedback'].apply(preprocess_text)
df['products']=df['products'].apply(preprocess_text) 
df['Name']=df['Name'].apply(preprocess_text)



# Function to retrieve order details based on Customer_ID
def get_order_details(customer_id):
    # Convert transaction_id to a consistent string format
    customer_id = str(customer_id)
    # Filter the dataset using the cleaned customer_ID
    order_details = df[df['Customer_ID'] == customer_id]
    
    # Check if the order exists
    if not order_details.empty:
        return order_details
    else:
        return "Sorry!Order details not found.Please Check the customer id."



# Function to retrieve Order status
def get_order_status(customer_id):
    customer_id=str(customer_id)
    # Filter the dataset using the cleaned customer_ID
    order_status = df.loc[df['Customer_ID'] == customer_id , 'Order_Status']    
    # Check if the order exists
    if not order_status.empty:
        return order_status.iloc[0]
    else:
        return "Sorry! Order not found.Please enter the correct customer id."
    
# Streamlit App Layout

st.title("My bot for handling customer Queries")
st.write("Hello! I'm your virtual assistant. How can I help you today?")


greetings = ["hi", "hello", "hey"]
questions = ["how are you?", "what's up?"]
responses = ["I'm doing well, thanks for asking!","Good,how are you?","Just hanging out", "waiting to chat!"]
farewells = ["bye", "goodbye", "see you later","thank you","thanks"]



# User Interaction Input
user_input=st.text_input("You:","")
if user_input:
    
    if any(user_input.lower() in greetings for greeting in greetings):
        st.write(f"Chatbot: {random.choice(greetings).capitalize()}!")
    elif any(user_input.lower() in questions for question in questions):
        st.write(f"Chatbot:{random.choice(responses)}")
    # Handle general "order" queries
    elif "order" in user_input.lower():
        st.write("Chatbot: It looks like you're asking about an order. Can you please specify if you want to check the 'order status' or retrieve 'order details'?")
        
        if "order status" in user_input.lower():
            st.write("Chatbot: Please enter your Customer ID to check the order status.")
            customer_id_input = st.text_input("Enter Customer ID for Order Status:", "")
            if customer_id_input:
                order_status = get_order_status(customer_id_input)
                st.write(f"Chatbot: Your order status is: {order_status}")
        if "order details" in user_input.lower():
            st.write("Chatbot: Please enter your Customer ID to retrieve your order details.")
            customer_id_input = st.text_input("Enter Customer ID for Order Details:", "")
            if customer_id_input:
                order_details = get_order_details(customer_id_input)
                st.write(f"Chatbot: Here are your order details:")
                st.dataframe(order_details)
    elif any(user_input.lower() in farewells for farewell in farewells):
        st.write(f"Chatbot: {random.choice(farewells)}")    
    
    

print(f"Chatbot:", {user_input})
          