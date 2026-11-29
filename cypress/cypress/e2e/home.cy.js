it('follows the plant care link from the shop', () => {
  cy.visit('cypress/fixtures/index.html');
  cy.contains('a', 'Plant care').click();
  cy.get('h1').should('have.text', 'Plant care');
});
