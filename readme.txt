pip install -r requirements.txt


run the code

uvicorn main:app --reload

Server runs at: http://127.0.0.1:8000/docs

Request

GET /analyze/


x-token: mysecuretoken


Supported models (e.g., gemini-1.5-pro)