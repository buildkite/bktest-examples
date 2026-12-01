function averageLineLength(lengths) {
  return lengths.reduce((total, length) => total + length, 0) / lengths.length;
}

module.exports = averageLineLength;
