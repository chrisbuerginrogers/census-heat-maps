# Census & Heat Maps

Two small, dependency-free web maps built on public data.

## `medford.html` — Heat severity vs. tree cover for Medford, MA

A slider blends between **urban heat severity** (1–5, relative to the rest of the city) and **tree canopy cover** (darker green = denser canopy).

### Run it

Requires only Python 3 (no packages to install):

```bash
python3 server.py            # serves on http://127.0.0.1:8766
# then open http://127.0.0.1:8766/medford.html
```

Use `python3 server.py 8800` for a different port. Opening the HTML file directly, or through VS Code Live Server, will **not** work: the page loads its map tiles and imagery through `server.py`, which fetches them for the browser (some browsers and extensions block these hosts when requested directly).

### Data sources

| Layer | Source |
|---|---|
| Heat severity | Trust for Public Land, [Heat Severity – USA 2022](https://www.arcgis.com/home/item.html?id=22be6dafba754c778bd0aba39dfc0b78) image service |
| Tree canopy | USFS NLCD Tree Canopy Cover, via the [geoplatform.gov image service](https://imagery.geoplatform.gov/iipp/rest/services/Vegetation/USFS_EDW_NLCD_TCC_CONUS/ImageServer) |
| City boundary | U.S. Census Bureau TIGERweb (Incorporated Places) |
| Basemap | Esri World Street Map |

These are third-party services; check each provider's terms before using this beyond personal or educational use. The proxy is for local use only, so don't expose it to the internet.

## `index.html` — ZIP code demographic map

Enter a ZIP code to see census tracts shaded by median household income, share of people of color, or share speaking a non-English language at home, plus the Trust for Public Land's urban heat severity layer. Heat severity is always drawn in the background; a continuous slider fades the tract shading (income, race, language) over it, or to "Heat only". Hover anywhere to see the tract's numbers plus the heat severity (1–5) of the exact 30 m pixel under the mouse. It runs entirely in the browser; open the file directly or use the GitHub Pages site. No API key needed.

Heat severity (rated 1–5 relative to each city, only available inside cities) comes from the same TPL image service as `medford.html`. If your browser blocks that host, run `python3 server.py` and open `http://127.0.0.1:8766/index.html`; the page falls back to the local proxy automatically.

Data: American Community Survey 5-year estimates by census tract, served by Esri's public Living Atlas ACS layers (U.S. Census Bureau data); tract boundaries from TIGERweb; ZIP lookup from Zippopotam.us; basemap from Esri. Median income is top-coded at $250,001 by the Census Bureau. (The Census Bureau's own data API now requires a key, so it isn't used.)

## Notes

Colors, legends and the tree/heat blend are defined in `medford.html`; the tree colormap lives in `server.py`.
