describe('plant care', () => {
  describe('watering guide', () => {
    it('reveals when to water a plant', () => {
      cy.visit('cypress/fixtures/care.html');
      cy.contains('summary', 'Watering').click();
      cy.contains('Water when the soil is dry.').should('be.visible');
    });

    it.skip('starts with the watering guide closed', () => {
      cy.visit('cypress/fixtures/care.html');
      cy.get('details').should('not.have.attr', 'open');
    });
  });
});
