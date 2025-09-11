const express = require('express');
const cors = require('cors');
const app = express();
const port = 3000;

app.use(cors())

app.get('/check', (req, res) => {
    res.sendStatus(200);
});

app.get('/get-data', (req, res) => {
    res.json({
        Instancia: "Maquina 1 - API1",
        Curso: "Seminario de sistemas 1 A",
        Grupo: "Grupo3 - HT2"
    });
});

app.listen(port, '0.0.0.0', () => {
    console.log(`API1 >> http://0.0.0.0:${port}`);
});