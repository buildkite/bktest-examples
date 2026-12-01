function kitePickupPanel(ready) {
  return `<h1>Custom kite pickup</h1>
    <p>${ready ? 'Ready at the workshop counter' : 'The kite is still being assembled'}</p>
    <button ${ready ? '' : 'disabled'}>Confirm pickup</button>`;
}

module.exports = { kitePickupPanel };
