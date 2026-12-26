const map = L.map("rides-map", { scrollWheelZoom: false }).setView([49.6, 3.5], 6);

const attrCarto = "&copy; OpenStreetMap contributors &copy; CARTO";
const dark  = L.tileLayer("https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png",
                          { attribution: attrCarto, subdomains: "abcd", maxZoom: 19 });
const light = L.tileLayer("https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}{r}.png",
                          { attribution: attrCarto, subdomains: "abcd", maxZoom: 19 });
const topo  = L.tileLayer("https://{s}.tile.opentopomap.org/{z}/{x}/{y}.png",
                          { attribution: "&copy; OpenStreetMap, SRTM | &copy; OpenTopoMap", maxZoom: 17 });

const esriAttr = "Tiles &copy; Esri &mdash; Esri, DeLorme, NAVTEQ, OpenStreetMap contributors";

const dark = L.tileLayer(
  "https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Base/MapServer/tile/{z}/{y}/{x}",
  { attribution: esriAttr, maxZoom: 16 });

const light = L.tileLayer(
  "https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}",
  { attribution: esriAttr, maxZoom: 16 });

const topo = L.tileLayer("https://{s}.tile.opentopomap.org/{z}/{x}/{y}.png",
  { attribution: "&copy; OpenStreetMap, SRTM | &copy; OpenTopoMap", maxZoom: 17 });

dark.addTo(map);
L.control.layers({ "Dark": dark, "Light": light, "Topo": topo }).addTo(map);

fetch("assets/data/rides.geojson")
  .then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
  .then(data => {
    if (!data.features || data.features.length === 0) {
      console.warn("rides.geojson has no rides");
      return;
    }
    const rides = L.geoJSON(data, {
      style: { color: "#FC4C02", weight: 3, opacity: 0.9 },
      onEachFeature: (f, layer) => layer.bindTooltip(
        `${f.properties.name} · ${f.properties.year} · ${f.properties.km} km`,
        { sticky: true }
      ),
    }).addTo(map);
    map.fitBounds(rides.getBounds(), { padding: [30, 30] });
  })
  .catch(err => console.error("Could not load rides:", err));

