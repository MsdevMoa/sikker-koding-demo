const express = require("express");
const { summer } = require("./summer");

const app = express();

app.get("/saldo", (req, res) => {
  // Fiktive tall. Ingen ekte data i dette repoet.
  res.json({ total: summer([1200, 350, 75]) });
});

if (require.main === module) {
  app.listen(3000, () => console.log("Lytter på http://localhost:3000"));
}

module.exports = app;
