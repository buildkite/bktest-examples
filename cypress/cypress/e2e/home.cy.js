it('opens the kite care guide from the handbook index', () => {
  cy.visit('cypress/fixtures/index.html');
  cy.contains('a', 'Kite care').click();
  cy.get('h1').should('have.text', 'Kite care');
});
