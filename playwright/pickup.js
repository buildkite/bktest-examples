function pickupPanel(ready) {
  return `<h1>Order pickup</h1>
    <p>${ready ? 'Ready at the counter' : 'Still being prepared'}</p>
    <button ${ready ? '' : 'disabled'}>Confirm pickup</button>`;
}

module.exports = { pickupPanel };
