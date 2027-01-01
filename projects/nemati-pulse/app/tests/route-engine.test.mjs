import test from "node:test";
import assert from "node:assert/strict";
import { buildRoute, getCompatibilityWarnings, QUALITY_GATES } from "../route-engine.mjs";

const sample = { garment:"jersey", substrate:"polyester", method:"sublimation", quantity:100, personalization:"yes", batch:"team" };

test("sublimation apparel route includes method-specific transfer operations", () => {
  const route = buildRoute(sample);
  assert.ok(route.some(step => step[0] === "انتقال حرارتی"));
  assert.ok(route.some(step => step[0] === "شخصی‌سازی"));
});

test("banner route includes finishing and delivery operations", () => {
  const route = buildRoute({...sample,garment:"banner",substrate:"flex",method:"large-format"});
  assert.ok(route.some(step => step[0] === "پس‌پردازش"));
  assert.ok(route.some(step => step[0] === "بسته‌بندی و تحویل"));
});

test("print methods produce distinct route operations", () => {
  const dtf = buildRoute({...sample,method:"dtf"}).map(step=>step[0]);
  const embroidery = buildRoute({...sample,method:"embroidery"}).map(step=>step[0]);
  assert.notDeepEqual(dtf,embroidery);
});

test("incompatible signage and textile combinations raise warnings", () => {
  assert.ok(getCompatibilityWarnings({...sample,garment:"banner",method:"dtf"}).length > 0);
  assert.ok(getCompatibilityWarnings({...sample,substrate:"cotton",method:"sublimation"}).length > 0);
});

test("quality gates are always defined", () => {
  assert.equal(QUALITY_GATES.length,4);
  assert.ok(QUALITY_GATES.every(g=>g.id && g.check));
});
