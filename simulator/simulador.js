const axios = require('axios');

async function enviar() {
    try {
        const temp = parseFloat((Math.random() * (110 - 20) + 20).toFixed(2));
        await axios.post('http://127.0.0.1:8000/log/sensor', {
            id_maquina: "UNIVESP-LORENA-01",
            temperatura: temp,
            pressao: 101.3
        }, { timeout: 2000 });
        console.log(`[SIMULADOR] Dado enviado: ${temp}°C`);
    } catch (e) {
        console.log("[ERRO] API offline. Religue o Terminal 1.");
    }
}
setInterval(enviar, 3000);