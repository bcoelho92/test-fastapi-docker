# Test-fastapi-docker

### Estrutura projeto

```
fastapi-docker/
│
├── app/
│   ├── main.py
│   └── requirements.txt
│
├── Dockerfile
└── docker-compose.yml
```
# Docker comands
### Construir a imagem
docker-compose build

### Iniciar o Scontainer
docker-compose up

### Para e remove containers criados pelo compose
docker-compose down 

### Chamadas API
* 👉 http://localhost:8001/docs
* 👉 http://localhost:8001/redoc
* 👉 http://localhost:8001/openapi.json
* 👉 http://localhost:8001
* 👉 http://localhost:8001/saudacao/seu_nome

# Outros comandos

* docker ps	- 'Lista containers rodando'
* docker images	- 'Mostra imagens criadas'
* docker stop fastapi_docker - 'Para o container'
* docker exec -it fastapi_docker bash - 'Entra dentro do container'
* docker logs fastapi_docker - 'Mostra os logs da aplicação'