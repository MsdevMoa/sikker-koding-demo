using Newtonsoft.Json;

// Fiktiv rapport. Ingen ekte data i dette repoet.
var rapport = new { Dato = DateOnly.FromDateTime(DateTime.Today), Total = 1625 };
Console.WriteLine(JsonConvert.SerializeObject(rapport));
