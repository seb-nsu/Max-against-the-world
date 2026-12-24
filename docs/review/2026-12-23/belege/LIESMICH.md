# Belege zum Review vom 23.12.2026

In diesem Ordner liegen die kleinen Belege: Protokolle, Messwerte und Bildschirmfotos bis 200 KB.

Die 78 GIFs und die 34 Bilder über 200 KB liegen seit dem 24.12.2026 nicht mehr im Repo. Das Repo ist öffentlich, und jeder Klon hätte die 19 MB sonst mitgeladen (Entscheidung E14 in `../bericht.md`).

## Wo die ausgelagerten Dateien liegen

- Auf dem Spiele-PC: `E:\Claude\Spiele-Basis\assets\max\referenzen\review-belege\2026-12-23\`, mit denselben Unterordnern wie hier (`an1`, `fi`, `pra` und so weiter).
- In der Git-Geschichte: Commit `987adce2` im Zweig von PR 173 enthält alle 306 Belege. Auf GitHub bleibt er über `refs/pull/173/head` erreichbar.

Ein Pfad wie `belege/an1/name.gif` im Bericht oder in den Notizen meint bei einer ausgelagerten Datei also `review-belege\2026-12-23\an1\name.gif` auf dem PC.

## Liste und Prüfsummen

`ausgelagert.sha256` nennt alle 112 ausgelagerten Dateien mit SHA-256. Prüfen im Zielordner auf dem PC:

```
sha256sum -c ausgelagert.sha256
```
