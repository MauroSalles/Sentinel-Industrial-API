# Imagem base Python otimizada
FROM python:3.11-slim

# Define diretório de trabalho
WORKDIR /app

# Copia apenas requirements primeiro (cache layer)
COPY requirements.txt .

# Instala dependências
RUN pip install --no-cache-dir -r requirements.txt

# Copia código da aplicação
COPY main.py .
COPY index.html .

# Expõe porta da API
EXPOSE 8000

# Comando para iniciar a aplicação
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
