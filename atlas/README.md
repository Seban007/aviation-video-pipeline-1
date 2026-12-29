# Infamous Atlas

Separate brand from the aviation channel: dark map, black-and-white cutouts, red pins and string, typed labels.
The white-canvas style and thumbnail rules in PRODUCTION_RULES.md do not apply here. No flashing, no overlapping text, and sharp, centred zooms still do.

1. `basemap.py <assets> <out>` builds the map (Natural Earth 10m/50m GeoJSON).
2. `art.py <work>` builds cutouts, cards and drawings from `<work>/img` (sources in `dillinger/IMAGE_LOG.md`).
3. `film.py <work> still 12.5` previews a frame. `film.py <work> seg i n` renders part i of n.
4. `mix.py <work>` makes the score and effects, and adds `<work>/out/gNN.wav` narration at each scene start.

Python packages: numpy scipy opencv-python-headless pillow pyproj rembg[cpu]. Photos, renders and audio are not in the repo.
