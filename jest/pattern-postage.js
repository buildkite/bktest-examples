function patternPostage(grams) {
  return grams <= 30 ? 125 : 180;
}

function patternMailingTotal(envelopes, grams) {
  return envelopes * patternPostage(grams);
}

module.exports = { patternPostage, patternMailingTotal };
