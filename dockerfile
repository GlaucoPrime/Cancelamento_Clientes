# Usa uma imagem Python estável
FROM python:3.12-slim

# Define o diretório de trabalho
WORKDIR /app

# Copia os arquivos do projeto
COPY . .

# Instala as dependências
RUN pip install --no-cache-dir -r requirements.txt

# Expõe a porta que o Render espera
EXPOSE 10000

# Comando para iniciar o Voilà
# Substitua "seu_notebook.ipynb" pelo nome exato do seu arquivo
CMD ["voila", "seu_notebook.ipynb", "--no-browser", "--port=10000", "--Voila.ip=0.0.0.0"]
