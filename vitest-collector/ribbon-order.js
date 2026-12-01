export function totalRibbonLength(lengths) {
  return lengths.reduce((total, length) => total + length, 0);
}

export function ribbonCountLabel(count) {
  return `${count} ${count === 1 ? 'ribbon' : 'ribbons'}`;
}
