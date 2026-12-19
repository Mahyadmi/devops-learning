FROM python:3.12-slim
WORKDIR /app
COPY app.py test_app.py ./
ENV HOST=0.0.0.0 PYTHONDONTWRITEBYTECODE=1
USER 10001
EXPOSE 8000
CMD ["python", "app.py"]
