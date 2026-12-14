# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 17, section 17.4 — page 196
# Extrait du fichier Dockerfile de l’application CampusIA (racine du dépôt)

FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY campusia ./campusia
COPY static ./static
COPY data ./data
COPY gouvernance ./gouvernance
RUN useradd --create-home campus && chown -R campus /app
USER campus
EXPOSE 8000
HEALTHCHECK CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/api/health')"
# Un seul processus : sessions et budget sont gardés en mémoire
CMD ["uvicorn", "campusia.api:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "1"]
