export function remainingStorage(limit, used) {
  return Math.max(limit - used, 0);
}

export function uploadFits(limit, used, size) {
  return size <= remainingStorage(limit, used);
}
