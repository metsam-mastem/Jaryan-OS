# Technical Design — Orbit → Karaj

## Architecture

```text
Semantic HTML / responsive CSS
        |
        +-- Three.js scene layer (decorative, progressive enhancement)
        |      star field / procedural Earth / atmosphere / camera
        |
        +-- GSAP ScrollTrigger
        |      chapter activation / telemetry / camera choreography
        |
        +-- Destination data contract
               |
               +-- verified business identity + address + coordinates
               +-- future geospatial adapter
                      +-- CesiumJS (globe / long-range flight)
                      +-- MapLibre GL JS (city / street / 3D buildings)
```

The current implementation intentionally keeps the geospatial adapter behind a boundary. This prevents fake precision while the exact shop address, imagery provider and data license remain unknown.

## Experience state machine

| State | Visual | UI telemetry | Exit condition |
|---|---|---|---|
| ORBIT | Star field, blue Earth, cockpit HUD | ~400 km illustrative altitude | Scroll / Begin descent |
| APPROACH | Earth enlarges, atmosphere strengthens | descent progress | chapter threshold |
| ATMOSPHERE | atmospheric narrative | region label, explicitly approximate | chapter threshold |
| CITY | Karaj identity panel | city acquisition | verified city data in later phase |
| STREET | street grid / pending map | awaiting exact address | verified coordinates |
| LANDED | shop terminal footer | destination identity | owner-confirmed record |

The displayed altitude in this prototype is illustrative animation data, not a live spacecraft position or measured flight path.

## Data contract

```json
{
  "destination_id": "karaj-shop-001",
  "verification_status": "UNVERIFIED",
  "business_name": null,
  "postal_address": null,
  "latitude": null,
  "longitude": null,
  "phone": null,
  "website": null,
  "opening_hours": null,
  "directions_url": null,
  "imagery": [],
  "rights_evidence": []
}
```

Do not replace nulls with guessed business data. A verified destination requires an owner-confirmed identity and address; geocoding output should be checked against the actual storefront.

## Implementation stages

### Stage A — prototype source (current)
- Responsive semantic HTML and CSS.
- Procedural Three.js Earth and star field.
- GSAP ScrollTrigger chapter states and progress telemetry.
- Destination placeholder clearly marked as unverified.

### Stage B — real geographic descent
- Select CesiumJS or MapLibre according to required visual fidelity, bundle size and target device.
- Select a tile/imagery provider after reviewing terms, attribution, quotas, caching and commercial use.
- Geocode owner-confirmed address; record source and confidence.
- Animate camera from globe to Karaj, then transition to city map.
- Show a visible map attribution control.

### Stage C — storefront landing
- Use licensed storefront photography or owner-provided images with documented permission.
- Display exact address, contact, opening hours and directions.
- Provide fallback static map/address when WebGL or network is unavailable.
- Keep the footer as the final scene, with the shop's real position and local context.

### Stage D — production hardening
- Commit lockfile and dependency audit.
- Browser tests at mobile/desktop breakpoints.
- Android performance, memory and thermal profiling.
- Reduced-motion and keyboard/accessibility checks.
- Verify map attribution, data freshness and provider terms.
- Record screenshots, build logs and acceptance evidence.

## Performance budgets (provisional targets)

| Metric | Target |
|---|---:|
| Initial JS transfer (excluding dependencies fetched lazily) | < 250 KB gzip |
| Device pixel ratio | cap 1.35 on small screens |
| Star count | <= 650 on small screens |
| 3D assets | no mandatory external models in MVP |
| Motion fallback | complete HTML story remains usable |
| Network dependency | no geospatial network request in Stage A |

These are engineering targets, not measured results.

## Risks and mitigations

- **Mobile GPU / battery:** low-power renderer, capped DPR, pause when tab hidden, reduced-motion fallback.
- **Map-provider terms:** adapter boundary, attribution and provider switchability.
- **False location claims:** explicit UNVERIFIED status until owner confirms destination.
- **Asset rights:** no bundled third-party imagery or models by default.
- **Offline behavior:** HTML narrative remains; map imagery and npm dependency acquisition require separately provisioned assets.
