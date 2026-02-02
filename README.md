# 🛡️ Sentinel Industrial API

Sistema de monitoramento de telemetria industrial em tempo real desenvolvido como projeto acadêmico da **Univesp - Engenharia de Computação**.

## 📋 Sobre o Projeto

Este é um projeto **Full-Stack** que demonstra conceitos fundamentais de:
- Desenvolvimento de APIs RESTful
- Sistemas distribuídos
- Comunicação entre diferentes ambientes (Python/Node.js)
- Validação e integridade de dados
- Visualização em tempo real

## 🏗️ Arquitetura

O sistema é composto por **3 camadas independentes**:

1. **Backend API (Python + FastAPI)**
   - Processamento e validação de dados
   - Documentação automática (OpenAPI/Swagger)
   - Endpoints RESTful

2. **Simulador IoT (Node.js)**
   - Emula sensores industriais
   - Envia dados a cada 3 segundos
   - Simula variações de temperatura

3. **Dashboard Web (HTML/CSS/JS)**
   - Interface de visualização
   - Atualização em tempo real
   - Sistema de alertas visuais

## 🚀 Funcionalidades

- ✅ Validação rigorosa de dados com Pydantic
- ✅ Alertas automáticos para condições críticas (temperatura > 100°C)
- ✅ Documentação interativa da API
- ✅ CORS configurado para integração frontend
- ✅ Código tipado e documentado

## 🛠️ Tecnologias Utilizadas

**Backend:**
- Python 3.11+
- FastAPI
- Pydantic
- Uvicorn

**Simulador:**
- Node.js
- Axios

**Frontend:**
- HTML5
- CSS3
- JavaScript (Vanilla)

## 📦 Instalação e Execução

### Pré-requisitos
- Python 3.11+
- Node.js 16+
- pip
- npm

### Passo a Passo

1. **Clone o repositório**
```bash
git clone https://github.com/MauroSalles/Sentinel-Industrial-API.git
cd Sentinel-Industrial-API
```

2. **Configure o ambiente Python**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

3. **Instale dependências do simulador**
```bash
cd simulator
npm install
cd ..
```

4. **Inicie a API** (Terminal 1)
```bash
uvicorn main:app --reload
```

5. **Inicie o simulador** (Terminal 2)
```bash
cd simulator
node simulador.js
```

6. **Abra o dashboard**
   - Abra o arquivo `index.html` no navegador
   - Ou acesse: `http://127.0.0.1:8000/docs` para a documentação interativa

## 📚 Endpoints da API

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/` | Informações da API |
| GET | `/health` | Status operacional |
| POST | `/log/sensor` | Registrar telemetria |
| GET | `/docs` | Documentação Swagger |
| GET | `/redoc` | Documentação ReDoc |

## 📊 Exemplo de Requisição

```json
POST /log/sensor
{
  "id_maquina": "UNIVESP-LORENA-01",
  "temperatura": 75.5,
  "pressao": 101.3
}
```

## 🎯 Aprendizados do Projeto

Este projeto inicial me permitiu desenvolver competências em:
- Estruturação de APIs REST
- Validação de dados em tempo real
- Integração entre diferentes linguagens
- Documentação técnica
- Versionamento com Git/GitHub

## 🔮 Melhorias Futuras

- [ ] Adicionar banco de dados (SQLite/PostgreSQL)
- [ ] Implementar autenticação JWT
- [ ] WebSocket para comunicação bidirecional
- [ ] Dashboard com gráficos históricos
- [ ] Testes unitários e de integração
- [ ] Deploy em Docker

## 👨‍🎓 Autor

**Estudante de Engenharia de Computação - Univesp**  
3º Semestre - 2026

---

> 💡 *Este é um projeto acadêmico inicial que demonstra fundamentos de desenvolvimento Full-Stack e integração de sistemas.*