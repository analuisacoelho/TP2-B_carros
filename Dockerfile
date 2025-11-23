FROM python:3.11-slim

# Instalar dependências necessárias para o lxml
RUN apt-get update && \
    apt-get install -y gcc libxml2-dev libxslt1-dev && \
    apt-get clean

# Diretório da aplicação
WORKDIR /app

# Copiar requirements
COPY requirements.txt .

# Instalar dependências Python
RUN pip install --no-cache-dir -r requirements.txt

# Copiar todo o código
COPY . .

# Porta do servidor XML-RPC
EXPOSE 9000

# Comando por omissão (servidor)
CMD ["python", "server.py"]
