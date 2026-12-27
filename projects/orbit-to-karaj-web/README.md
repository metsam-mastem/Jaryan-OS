# ORBIT → KARAJ — Cinematic Web Journey

**Project ID:** JOS-WEB-ORBIT-KARAJ-001  
**Status:** IMPLEMENTED (prototype source) · REAL-WORLD DESTINATION: BLOCKED pending verified shop details  
**Parent system:** Media & Motion Foundry  
**Scenario:** cinematic commercial website / geospatial narrative / interactive landing page

## Intent

A one-page, mobile-first website that turns the visitor's journey into a cinematic descent: spacecraft/orbit → Earth → Iran → Karaj → district → street → a verified shop. The final destination is the footer itself: the page must land on a real place, not end with a generic link farm.

The supplied reference video is a 69.6-second mobile capture of a minimalist portfolio website. Observable patterns include a restrained header, full-bleed atmospheric imagery, large white type, dark translucent form panels, editorial Logbook sections, and a persistent contact CTA. The spacecraft-to-shop journey is the creative extension requested by the project owner.

## Included source

- `index.html`: semantic page structure and section narrative.
- `src/style.css`: responsive visual system, cockpit HUD, transitions and reduced-motion behavior.
- `src/main.js`: Three.js procedural Earth/space scene and GSAP ScrollTrigger choreography.
- `package.json`: exact dependency versions (lockfile generation pending) and local development scripts.

## Run locally

Requirements: Node.js 20+ and npm.

```bash
npm install
npm run dev
npm run build
npm run preview
```

The prototype uses Three.js and GSAP from npm. It does not call Emergent, does not require an account, and does not embed external AI services.

## Scene choreography

1. **BOOT / ORBIT:** cockpit frame, starfield, Earth horizon, mission status.
2. **APPROACH:** camera closes on the planet; altitude and progress telemetry update.
3. **ATMOSPHERE:** the globe becomes the visual transition surface; narrative introduces the destination.
4. **IRAN / KARAJ:** geographic identity is presented as a planned camera handoff. No false claim of precise satellite imagery is made.
5. **DISTRICT / STREET:** reserved for geocoded map/imagery integration after the address is verified.
6. **SHOP / LANDING:** real storefront, address, opening hours, contact and directions populate the terminal footer.

## Geospatial implementation boundary

The current prototype draws a stylized procedural Earth and a designed destination panel. It is not a geospatially accurate globe-to-door navigation system yet. For the next stage:
- Use CesiumJS `Camera.flyTo` for coordinate-accurate globe-to-ground camera flights, or MapLibre GL JS for a lighter map-first city experience.
- Use an approved tile/imagery provider with documented attribution, caching, rate limits and production terms.
- Never assume OpenStreetMap's public tile or Nominatim endpoints are unrestricted production infrastructure.
- Do not display a shop pin, address, route or storefront as verified until the owner supplies or confirms the exact shop identity and address.

## Data contract — destination

`src/main.js` contains an intentionally unverified placeholder destination. Replace it only with owner-confirmed data:
- business name
- full postal address
- latitude / longitude
- contact number and public website
- opening hours
- image rights / photographer attribution
- directions URL

## Performance and accessibility

- The visual layer is progressive enhancement; the narrative remains readable without WebGL.
- Reduced-motion preference disables scroll-linked scene choreography.
- WebGL context failure is handled by retaining the HTML experience.
- Mobile devices receive a lower star count and capped pixel ratio.
- The prototype avoids downloading large 3D assets or model weights.

## Not included / NOT RUN

- No real shop data or geocoding has been supplied.
- No production map tiles, satellite imagery, 3D city mesh or street-level imagery are bundled.
- No third-party image/media assets are redistributed.
- Browser/device visual QA, Android battery profiling, production map-provider review and end-to-end route accuracy are NOT RUN.
- This project does not replace the existing Media & Motion Foundry runtime; it is a scenario project using shared production infrastructure.

## Governance

This project is additive and is stacked on the Universal Creative Production Atlas branch. It does not merge or alter PR #483, #484 or #485. All third-party assets and services retain their own licenses and terms.
