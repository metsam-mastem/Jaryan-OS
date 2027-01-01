# Domain Atlas — Performance Wear & Print Production

## Territories
| Territory | Subdomains | Outputs |
|---|---|---|
| Product engineering | product family, fit, size range, pattern, construction, BOM, tech pack | controlled product spec |
| Materials | fiber, yarn, knit/weave, weight, stretch, finish, color, lot | material/lot record |
| Artwork & prepress | rights, vector/raster, separations, color, placement, repeat, bleed, preflight | production artwork |
| Decoration | sublimation, DTF, screen, embroidery, HTV, large format | approved method + sample |
| Manufacturing | marker, cutting, sewing, assembly, finishing | operation traveler |
| Quality | incoming, first article, in-process, final, NCR, rework | inspection/release record |
| Planning | order decomposition, routing, capability, WIP, revisions | planned work order |
| Delivery | labels, packing, manifest, handover, feedback | delivery record |

## Product families
Teamwear (jersey, shorts, training top, tracksuit); combat sports (rashguard, fight shorts, compression base layer, martial arts uniform); training apparel; accessories; commercial print (banner/flex and display graphics). This is a domain taxonomy, not a verified live catalog.

## Material dimensions
Fiber composition/blend; construction; mass per area; usable width; stretch/recovery; finish; print compatibility; dimensional stability; color/lot; care/performance requirements; supplier and evidence provenance. Never infer compatibility from fiber name alone.

## Decoration method cues
- Sublimation: often used for polyester-rich textile; validate exact fiber, dye, heat exposure and transfer system.
- DTF: transfer system can support varied apparel; validate film, ink, adhesive, cure, press and wash/stretch performance.
- Screen: useful for spot-color/repeat work; evaluate separations, screen setup, ink/substrate match and cure.
- Embroidery: evaluate stitch file/density, backing, needle/thread, distortion and fabric damage.
- HTV: evaluate film, cut/weed complexity, stretch, heat sensitivity and edge lift.
- Large format: evaluate media/ink match, environment, viewing distance and finishing.

These are decision cues only. Representative samples and manufacturer instructions are required before production approval.

## Capability maturity
1. Knowledge capability — method documented.
2. Prototype capability — route can be simulated.
3. Business capability — equipment, operator and process evidenced.
4. Qualified capability — repeatable trials and acceptance criteria pass.
5. Available capacity — current resources and schedule confirm a specific job.
PULSE v0.1 demonstrates levels 1–2 only.

## Core entities and relations
Product → variants/revisions/BOM; Material → composition/lot/supplier evidence; Artwork → revision/placements; Decoration method → substrate compatibility/recipe; Work order → line items/route; Route → ordered operations/gates; Inspection → method/sample/result/disposition; NCR → rework/concession/reject; Delivery → packed quantities/handover.

## Glossary
Tech pack: controlled manufacturing specification. BOM: bill of materials. Prepress: artwork preparation. Marker: optimized pattern layout. First article: initial sample approval. Traveler: record accompanying work through operations. NCR: nonconformance report. Rework: approved correction operation.
