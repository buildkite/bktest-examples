export function subtotal(prices) {
  return prices.reduce((total, price) => total + price, 0);
}

export function itemCountLabel(count) {
  return `${count} ${count === 1 ? 'item' : 'items'}`;
}
