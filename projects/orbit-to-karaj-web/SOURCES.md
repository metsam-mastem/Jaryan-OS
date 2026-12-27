# Source & Research Register

**Reviewed:** 2026-12-28  
**Scope:** technical references for the Orbit → Karaj cinematic website.  
**Rule:** source code and documentation are referenced, not copied wholesale. Each external package, map service, tile set, image, model and font must retain its own license and terms.

| ID | Source | Use in this project | License / terms note | Status |
|---|---|---|---|---|
| SRC-001 | [Three.js manual — Creating a scene](https://threejs.org/manual/pages/creating-a-scene.html) | Scene, camera, renderer and render loop | MIT project; verify current package license at acquisition | RESEARCHED |
| SRC-002 | [Three.js WebGLRenderer API](https://threejs.org/docs/pages/WebGLRenderer.html) | WebGL2 renderer, sizing, animation loop | API reference; pin package version | RESEARCHED |
| SRC-003 | [GSAP ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/) | Scroll-linked choreography, scrub and trigger boundaries | GSAP license and current distribution terms must be reviewed for intended commercial use | RESEARCHED |
| SRC-004 | [CesiumJS camera guide](https://cesium.com/learn/cesiumjs-learn/cesiumjs-camera/) | Future coordinate-accurate globe-to-ground flight | CesiumJS code license and imagery/terrain data terms are separate | RESEARCHED |
| SRC-005 | [MapLibre GL JS](https://maplibre.org/projects/gl-js/) | Lighter map-first city and building layer | BSD-3-Clause project; basemap/tile data have separate terms | RESEARCHED |
| SRC-006 | [MapLibre 3D terrain example](https://maplibre.org/maplibre-gl-js/docs/examples/3d-terrain/) | Future terrain transition | Example's tile provider and data terms must be checked independently | RESEARCHED |
| SRC-007 | [MapLibre 3D buildings example](https://github.com/maplibre/maplibre-gl-js-docs/blob/main/docs/pages/example/3d-buildings.html) | Building extrusion implementation reference | Example style/data provider is not automatically reusable | RESEARCHED |
| SRC-008 | [OpenStreetMap copyright and license](https://www.openstreetmap.org/copyright) | Attribution and ODbL awareness for OSM-derived data | ODbL; attribution required; share-alike may apply to derivative databases | RESEARCHED |
| SRC-009 | [OSMF tile usage policy](https://operations.osmfoundation.org/policies/tiles/) | Prevent misuse of community tile servers | Public tile service is not an unrestricted production CDN | RESEARCHED |
| SRC-010 | [Nominatim usage policy](https://operations.osmfoundation.org/policies/nominatim/) | Address lookup policy if public Nominatim is considered | Public endpoint has strict rate and use limits; use a switchable provider and caching | RESEARCHED |
| SRC-011 | [Vite guide](https://vite.dev/guide/) | Local development/build workflow | MIT project; verify version and transitive dependencies at lockfile generation | RESEARCHED |

## Source acquisition policy

1. Prefer official documentation and upstream repositories over tutorials and reposted code.
2. Pin dependency versions and commit the package lockfile after an actual npm install.
3. Record the exact upstream version, URL, retrieval date, license identifier and checksum for any vendored source.
4. Do not copy entire libraries into this project when package-manager installation is sufficient.
5. Do not download imagery, 3D city models, street photographs, fonts or model weights without explicit rights and attribution review.
6. Do not treat a public API endpoint as a free production SLA.
7. For map data, show required attribution in the actual rendered interface, not only in documentation.
8. Keep proprietary keys and private data out of Git; use environment variables and provider adapters.

## Research findings

- Three.js provides the scene/camera/renderer primitives needed for the stylized orbital scene.
- GSAP ScrollTrigger supports scrubbed and pinned scroll-linked timelines; the current prototype uses basic scroll-triggered state and can be expanded into a fully choreographed master timeline.
- CesiumJS is the stronger candidate for a true globe-to-coordinate flight.
- MapLibre GL JS is a lighter candidate for the city/street phase and can render terrain and extruded building layers when the selected vector/raster source contains appropriate data.
- OpenStreetMap data, public tile servers and Nominatim geocoding are distinct things with different policies. Do not assume one grants unrestricted access to the others.

No third-party binary assets are bundled in this project.
