
PYTHON FASTAPI SIGNUP PROJECT

PROJECT OVERVIEW:
This is a Python-based Signup System.
Frontend is built using Streamlit.
Backend is built using FastAPI.

TECHNOLOGIES USED:
- Python
- FastAPI
- Streamlit
- Requests
- Pydantic

PROJECT FLOW:
1. User fills signup form in Streamlit UI.
2. Data is sent to FastAPI using POST request.
3. FastAPI validates data using Pydantic.
4. API sends success response.
5. Message is shown on UI.

HOW TO RUN PROJECT:
1. Install requirements:
   pip install fastapi uvicorn streamlit requests

2. Run backend:
   uvicorn main:app --reload

3. Run frontend:
   streamlit run app.py

FUTURE IMPROVEMENTS:
- Database integration
- Password hashing
- Login system
- JWT authentication
