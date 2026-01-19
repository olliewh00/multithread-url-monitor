FROM python:3.11-slim
WORKDIR /app
RUN pip install requests
COPY . .
# This keeps the logs updating in real-time in your terminal
ENV PYTHONUNBUFFERED=1 
CMD ["python", "monitor.py"]