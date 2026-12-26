import json, pathlib
import gpxpy

SRC = pathlib.Path("/Users/ryuvaraj/Dropbox/gpx_rides/")
OUT = pathlib.Path("/Users/ryuvaraj/Dropbox/website/rakesh-yuvaraj.github.io/assets/data/rides.geojson")
OUT.parent.mkdir(parents=True, exist_ok=True)

features = []
for path in sorted(SRC.glob("*.gpx")):
    gpx = gpxpy.parse(path.read_text(encoding="utf-8"))
    gpx.simplify(max_distance=20)  # metres; keeps the file small

    points = [p for t in gpx.tracks for s in t.segments for p in s.points]
    if not points:
        continue

    # Privacy: drop points within 2 km of start and end (your home is in Reims).
    start, end = points[0], points[-1]
    points = [p for p in points
              if p.distance_2d(start) > 2000 and p.distance_2d(end) > 2000]

    year = gpx.get_time_bounds()[0].year
    features.append({
        "type": "Feature",
        "properties": {
            "name": path.stem.replace("-", " ").title(),
            "year": year,
            "km": round(gpx.length_2d() / 1000),
        },
        "geometry": {
            "type": "LineString",
            "coordinates": [[p.longitude, p.latitude] for p in points],
        },
    })

OUT.write_text(json.dumps({"type": "FeatureCollection", "features": features}))
print(f"Wrote {len(features)} rides to {OUT}")
