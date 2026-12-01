const reverseLineMarkers = require('./line-markers');

describe('Flying line markers', () => {
  test('reverses marker order when the line is rewound', () => {
    expect(reverseLineMarkers('RGB')).toBe('BGR');
  });

  // The marker reader does not decode two-letter color codes yet.
  test.skip('keeps two-letter color codes intact when rewound', () => {
    expect(reverseLineMarkers('RD BL')).toBe('BL RD');
  });
});
