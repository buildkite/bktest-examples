export function remainingRackSlots(limit, used) {
  return Math.max(limit - used, 0);
}

export function sailsFit(limit, used, sails) {
  return sails <= remainingRackSlots(limit, used);
}
