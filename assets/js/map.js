const MAP_STYLE = "https://tiles.openfreemap.org/styles/positron";

// Road classes to hide: motorways, trunk roads and primary roads.
const HIDE_ROADS = /motorway|trunk|primary/;

const map = new maplibregl.Map({
  container: "rides-map",
  style: MAP_STYLE,
  center: [3.5, 49.6],
  zoom: 5,
  attributionControl: { compact: true },
});
map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "top-right");

// Hide the main roads and their labels, keeping forests, water and towns.
function cleanStyle() {
  for (const layer of map.getStyle().layers) {
    const src = layer["source-layer"];
    const hideRoad = src === "transportation" && HIDE_ROADS.test(layer.id);
    const hideName = src === "transportation_name" && layer.type === "symbol";
    if (hideRoad || hideName) {
      map.setLayoutProperty(layer.id, "visibility", "none");
    }
  }
}

map.on("load", () => {
  cleanStyle();
  addRides();
});

function addRides() {
  map.addSource("rides", { type: "geojson", data: rides });
  map.addLayer({
    id: "rides-glow", type: "line", source: "rides",
    paint: { "line-color": "#FC4C02", "line-width": 6, "line-opacity": 0.25, "line-blur": 3 },
  });
  map.addLayer({
    id: "rides-line", type: "line", source: "rides",
    layout: { "line-join": "round", "line-cap": "round" },
    paint: { "line-color": "#FC4C02", "line-width": 3 },
  });
}

let rides = null;
fetch("assets/data/rides.geojson")
  .then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
  .then(data => {
    rides = data;
    if (!data.features.length) { console.warn("rides.geojson has no rides"); return; }
    if (map.isStyleLoaded()) addRides();
    const bounds = new maplibregl.LngLatBounds();
    data.features.forEach(f => f.geometry.coordinates.forEach(c => bounds.extend(c)));
    map.fitBounds(bounds, { padding: 40, duration: 0 });
  })
  .catch(err => console.error("Could not load rides:", err));
