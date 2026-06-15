FROM python:3.13-slim
WORKDIR /app
COPY requirements-py313.txt .
RUN pip install --no-cache-dir -r requirements-py313.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app/streamlit_app.py", "--server.address=0.0.0.0"]
