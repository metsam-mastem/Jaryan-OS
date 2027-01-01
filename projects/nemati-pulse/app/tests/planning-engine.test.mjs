import test from "node:test";
import assert from "node:assert/strict";
import { calculateBomRequirements, orderOperations, evaluateWorkCenter, buildPlanningSnapshot } from "../planning-engine.mjs";

test("BOM gross requirement includes explicit allowance without implying stock", () => {
  const [line] = calculateBomRequirements([{material_id:"FAB-01",unit:"m",per_unit:1.4,allowance_pct:5}],100);
  assert.equal(line.net_required,140);
  assert.equal(line.gross_required,147);
  assert.equal(line.stock_status,"UNKNOWN_NOT_CHECKED");
});

test("BOM rejects missing provenance fields and invalid allowance", () => {
  assert.throws(() => calculateBomRequirements([{unit:"m",per_unit:1}],10));
  assert.throws(() => calculateBomRequirements([{material_id:"F",unit:"m",per_unit:1,allowance_pct:101}],10));
});

test("operations are topologically ordered and cycles are rejected", () => {
  const result = orderOperations([{id:"C",depends_on:["B"]},{id:"A"},{id:"B",depends_on:["A"]}]);
  assert.deepEqual(result.map(x=>x.id),["A","B","C"]);
  assert.throws(() => orderOperations([{id:"A",depends_on:["B"]},{id:"B",depends_on:["A"]}]),/cycle/);
});

test("work-center match requires evidence and confirmed availability", () => {
  const op = {capability:"sewing"};
  assert.equal(evaluateWorkCenter(op,[]).state,"UNVERIFIED");
  assert.equal(evaluateWorkCenter(op,[{id:"WC-1",capabilities:["sewing"]}]).state,"UNVERIFIED");
  assert.equal(evaluateWorkCenter(op,[{id:"WC-1",capabilities:["sewing"],capability_state:"VERIFIED",capability_evidence:"EV-1"}]).state,"AVAILABILITY_UNKNOWN");
  assert.equal(evaluateWorkCenter(op,[{id:"WC-1",capabilities:["sewing"],capability_state:"VERIFIED",capability_evidence:"EV-1",availability_state:"AVAILABLE_CONFIRMED"}]).state,"CANDIDATES_AVAILABLE");
});

test("planning snapshot blocks release when material stock and resources are unknown", () => {
  const snapshot = buildPlanningSnapshot({
    quantity:20,
    bom:[{material_id:"FAB-01",unit:"m",per_unit:1.2}],
    operations:[{id:"CUT",capability:"cutting"},{id:"SEW",capability:"sewing",depends_on:["CUT"]}],
    workCenters:[]
  });
  assert.equal(snapshot.readiness,"BLOCKED_OR_UNVERIFIED");
  assert.equal(snapshot.blockers.length,3);
  assert.ok(snapshot.constraints.some(x=>x.includes("No production release")));
});
