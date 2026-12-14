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

Enter a ZIP code to see census tracts shaded by median income, share of people of color, or share speaking a non-English language at home (slider switches layers). Open the file directly in a browser.

Uses U.S. Census ACS 5-year (2023) data. If the Census API rejects requests, paste a free key from <https://api.census.gov/data/key_signup.html> into the sidebar box. This page has not been tested against live Census data.

## Notes

Colors, legends and the tree/heat blend are defined in `medford.html`; the tree colormap lives in `server.py`.
