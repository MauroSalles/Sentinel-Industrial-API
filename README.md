# Sentinel Industrial: Monitoramento e Integridade de Dados 🛡️

Este projeto demonstra um ecossistema **Full-Stack Industrial** desenvolvido para monitoramento de telemetria em tempo real, com foco em segurança de dados e interoperabilidade.

## 🏗️ Arquitetura do Sistema
O sistema é composto por três camadas distintas:
1. **Core API (Python/FastAPI):** Motor de processamento com validação rigorosa de dados (Pydantic).
2. **Industrial Simulator (Node.js/Axios):** Emulador de dispositivos IoT/CLP para geração de tráfego de rede.
3. **Control Dashboard (HTML/CSS/JS):** Painel de visualização em tempo real com lógica de alertas críticos.

## 🚀 Diferenciais Técnicos
- **Validação Fail-Fast:** Bloqueio automático de entradas espúrias (ex: temperaturas > 150°C).
- **CORS Management:** Configuração de políticas de segurança para integração entre origens distintas.
- **Sistemas Distribuídos:** Comunicação assíncrona entre ambientes Python e Node.js via REST.

## 🛠️ Como Executar
1. Instale as dependências: `pip install -r requirements.txt` e `npm install` (na pasta simulator).
2. Inicie a API: `uvicorn main:app --reload`
3. Inicie o simulador: `node simulator/simulador.js`
4. Abra o `index.html` no navegador.

---
*Desenvolvido como projeto prático de Engenharia de Computação (Univesp).*