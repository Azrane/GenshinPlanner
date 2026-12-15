# Genshin Planner

Releases and game data for Genshin Planner, a native Windows ascension planner for
Genshin Impact.

## Data

The app checks `data/genshinplanner_manifest.json` at startup and every 12 hours of use,
and offers to download newer data. Nothing is applied without asking.

| File | Contents |
|---|---|
| `genshinplanner_manifest.json` | Game version and source commit of the current data |
| `genshinplanner_gamedata.json` | Characters, weapons, materials and crafting |
| `genshinplanner_lists.json` | Checklists: achievements, spincrystals, recipes, furnishing and set blueprints, wind gliders, books |

Current data: game version 7.3.0.

The data is generated from [AnimeGameData](https://github.com/DimbreathBot/AnimeGameData).
Genshin Impact and its content belong to HoYoverse; this project isn't affiliated with them.
