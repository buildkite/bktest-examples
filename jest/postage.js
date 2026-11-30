function letterRate(grams) {
  return grams <= 30 ? 125 : 180;
}

function mailingTotal(letters, grams) {
  return letters * letterRate(grams);
}

module.exports = { letterRate, mailingTotal };
