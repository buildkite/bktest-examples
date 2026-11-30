describe('plant care', () => {
  describe('watering guide', () => {
    it('reveals when to water a plant', () => {
      cy.visit('cypress/fixtures/care.html');
      cy.contains('summary', 'Watering').click();
      cy.contains('Water when the soil is dry.').should('be.visible');
    });
  });
});
