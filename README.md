# Retail Customer Support Chatbot

## Project Overview
This project is an interactive **customer support chatbot** built with Python and Streamlit. 

It allows retail customers to:

- Retrieve **order details** based on their Customer ID.
- Check the **status of an order**.
- Interact with the chatbot for greetings, casual questions, and farewells.

The chatbot uses **transaction data** from `retail_data.csv` and demonstrates **data preprocessing, text handling, and a web-based GUI**.

---

## Features

1. **Chatbot Interaction**
   - Responds to greetings like `hi`, `hello`, `hey`.
   - Responds to casual questions like `how are you?`, `what's up?`.
   - Provides **order details** or **order status** when a valid Customer ID is entered.
   - Handles farewells like `bye`, `thank you`, `goodbye`.

2. **Order Lookup**
   - Uses `Customer_ID` from `retail_data.csv`.
   - Displays order details including:  
     `Transaction_ID`, `Product_Brand`, `Product_Type`, `Feedback`, `products`, `Name`, `Order_Status`.

3. **Error Handling**
   - Alerts if the dataset file is missing.
   - Notifies if the Customer ID does not exist.

---

## Technologies Used

- Python 3.12
- Streamlit
- Pandas
- NumPy
- Regular Expressions (`re`)
- Random Module

---

## Dataset

- **File:** `retail_data.csv`  
- **Columns:**
  - `Transaction_ID`
  - `Customer_ID`
  - `Product_Brand`
  - `Product_Type`
  - `Feedback`
  - `products`
  - `Name`
  - `Order_Status`

- Used to retrieve **order details** and **order status**.

Usage

Chatbot Interaction

Type greetings like hi → Chatbot responds.

Ask casual questions like how are you? → Chatbot responds randomly.

For order queries:

Type "order status" → Enter Customer ID to get the status.

Type "order details" → Enter Customer ID to view order information in a table.
---

Project Structure

/project-root
│
├── app.py              # Streamlit app code
├── retail_data.csv     # Retail transaction data
├── README.md           # Project description


Future Enhancements

Improve chatbot with NLP capabilities for more natural conversation.
Deploy online using Streamlit Cloud.

Conclusion

This project demonstrates a Python-based retail customer support chatbot with a Streamlit web interface.
It allows users to quickly check order details and status using Customer ID while supporting basic conversational interactions.