describe('Kite care', () => {
  describe('cleaning guide', () => {
    it('reveals how to rinse salt off a kite sail', () => {
      cy.visit('cypress/fixtures/care.html');
      cy.contains('summary', 'Cleaning').click();
      cy.contains('Rinse salt off the sail with fresh water.').should('be.visible');
    });
  });
});
