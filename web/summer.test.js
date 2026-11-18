const test = require("node:test");
const assert = require("node:assert");
const { summer } = require("./summer");

test("summerer en liste", () => {
  assert.strictEqual(summer([1200, 350, 75]), 1625);
});
