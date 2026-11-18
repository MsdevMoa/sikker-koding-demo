# sikker-koding-demo

Fiktivt demorepo for sesjonen **Secure Coding – fem vaner som stopper de vanligste lekkasjene**.

> Alt her er oppdiktet. Passord, nøkler og kontonavn er falske og har aldri virket.
> Noen pakker er **bevisst utdaterte og sårbare**, så Dependabot har noe å vise. Ikke kopier versjonene.

| Mappe | Økosystem | Hva den viser |
|---|---|---|
| `web/` | npm (Node 22) | `package-lock.json`, `npm ci`, `.npmrc` med cooldown |
| `analyse/` | Python (pip / uv) | `requirements.txt` med hasher, hemmelighet fra miljøvariabel |
| `dotnet/` | NuGet (.NET 10) | `RestorePackagesWithLockFile`, sårbar Newtonsoft.Json |
| `dbt/` | dbt Hub | Låst versjon i `packages.yml`, `package-lock.yml` fra `dbt deps` |
| `eksempler/` | Alle | Slik peker du alt mot ett internt repo (Nexus), uten fallback |
| `.github/` | GitHub | CI, dependency review og Dependabot |

## Vanene

1. Hemmeligheter ut av koden
2. Git glemmer ingenting
3. Vit hva du henter inn
4. Tenk før du limer inn
5. La maskinen sjekke
