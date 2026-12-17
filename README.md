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
| `genshinplanner_icons.json` | Every icon the game data uses (the list `icons/` must cover) |

Current data: game version 7.3.0.

## Icons

`icons/` holds every icon the app shows, at full size, named as in the game files
(`UI_AvatarIcon_Nahida.png`, `UI_ItemIcon_104003.png`…). The app downloads any it doesn't
have from here, one at a time, and never from other sites.

The **Icons** action (`.github/workflows/icons.yml`) keeps the folder complete. It runs when
`data/genshinplanner_icons.json` changes, once a day, and by hand from the Actions tab. It
downloads any listed icon that `icons/` lacks from the community hosts (gi.yatta.moe, then
enka.network) and commits them. Icons no host has yet (common for a day or two after a
patch) are listed in `MISSING_ICONS.md` and retried the next day.

To add the first batch from your own icon cache instead of downloading them all:

```
powershell -ExecutionPolicy Bypass -File tools\copy-icons.ps1
```

It copies only the listed icons from `%AppData%\GenshinPlanner\icons` (or `-From <folder>`)
into `icons/`. Commit and push; the action then fetches anything that was missing.

The data is generated from [AnimeGameData](https://github.com/DimbreathBot/AnimeGameData).
Genshin Impact and its content belong to HoYoverse; this project isn't affiliated with them.
