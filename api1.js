const express = require('express');
const app = express();
const port = 3000;

app.get('/check', (req, res) => {
    res.sendStatus(200);
});

app.get('/info', (req, res) => {
    res.json({
        Instancia: "Maquina 1 - API1",
        Curso: "Seminario de sistemas 1 A",
        Grupo: "Grupo3"
    });
});

app.listen(port, () => {
    console.log(`API1 >> http://localhost:${port}`);
});
