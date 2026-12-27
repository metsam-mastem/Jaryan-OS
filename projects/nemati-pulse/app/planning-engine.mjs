/** Planning primitives. They calculate requirements and dependencies only; they do not claim stock, capacity or machine availability. */
export function calculateBomRequirements(lines, quantity) {
  if (!Number.isInteger(quantity) || quantity < 1) throw new Error("quantity must be a positive integer");
  return lines.map((line) => {
    if (!line.material_id || !line.unit || !Number.isFinite(line.per_unit) || line.per_unit <= 0) {
      throw new Error("each BOM line needs material_id, unit and positive per_unit");
    }
    const allowance = line.allowance_pct ?? 0;
    if (!Number.isFinite(allowance) || allowance < 0 || allowance > 100) {
      throw new Error("allowance_pct must be between 0 and 100");
    }
    const net = line.per_unit * quantity;
    return {
      material_id: line.material_id,
      unit: line.unit,
      net_required: Number(net.toFixed(4)),
      allowance: Number((net * allowance / 100).toFixed(4)),
      gross_required: Number((net * (1 + allowance / 100)).toFixed(4)),
      stock_status: "UNKNOWN_NOT_CHECKED"
    };
  });
}

export function orderOperations(operations) {
  const byId = new Map(operations.map(op => [op.id, op]));
  if (byId.size !== operations.length) throw new Error("operation ids must be unique");
  for (const op of operations) {
    for (const dep of op.depends_on ?? []) {
      if (!byId.has(dep)) throw new Error(`missing dependency: ${dep}`);
    }
  }
  const visited = new Set();
  const active = new Set();
  const ordered = [];
  function visit(id) {
    if (active.has(id)) throw new Error("dependency cycle detected");
    if (visited.has(id)) return;
    active.add(id);
    const op = byId.get(id);
    for (const dep of op.depends_on ?? []) visit(dep);
    active.delete(id);
    visited.add(id);
    ordered.push(op);
  }
  for (const op of operations) visit(op.id);
  return ordered;
}

export function evaluateWorkCenter(operation, workCenters) {
  const candidates = workCenters.filter(center =>
    center.capabilities?.includes(operation.capability)
  );
  if (!candidates.length) return { state: "UNVERIFIED", candidates: [], reason: "No evidenced work-center capability match." };
  const verified = candidates.filter(center =>
    center.capability_evidence && center.capability_state === "VERIFIED"
  );
  if (!verified.length) return { state: "UNVERIFIED", candidates: candidates.map(x => x.id), reason: "Capability is listed but not evidenced as verified." };
  const available = verified.filter(center => center.availability_state === "AVAILABLE_CONFIRMED");
  if (!available.length) return { state: "AVAILABILITY_UNKNOWN", candidates: verified.map(x => x.id), reason: "Capability evidence exists; current availability is not confirmed." };
  return { state: "CANDIDATES_AVAILABLE", candidates: available.map(x => x.id), reason: "Candidates only; assignment still requires authorized planning." };
}

export function buildPlanningSnapshot({ quantity, bom, operations, workCenters = [] }) {
  const materialRequirements = calculateBomRequirements(bom, quantity);
  const orderedOperations = orderOperations(operations);
  const resourceChecks = orderedOperations.map(operation => ({
    operation_id: operation.id,
    ...evaluateWorkCenter(operation, workCenters)
  }));
  const blockers = [
    ...resourceChecks.filter(x => x.state !== "CANDIDATES_AVAILABLE").map(x => ({
      type: "RESOURCE_EVIDENCE",
      operation_id: x.operation_id,
      state: x.state,
      reason: x.reason
    })),
    ...materialRequirements.map(x => ({
      type: "MATERIAL_STOCK",
      material_id: x.material_id,
      state: x.stock_status
    }))
  ];
  return {
    record_type: "SYNTHETIC_PLANNING_SNAPSHOT",
    quantity,
    material_requirements: materialRequirements,
    ordered_operations: orderedOperations,
    resource_checks: resourceChecks,
    readiness: blockers.length ? "BLOCKED_OR_UNVERIFIED" : "CANDIDATES_READY_FOR_REVIEW",
    blockers,
    constraints: ["No inventory reservation", "No machine assignment", "No capacity or due-date calculation", "No production release"]
  };
}
