describe('My First Test', ()=>{
    ImageTrack('Visit Cypress Docs Page',()=>{
        cy.visit('https://docs.cypress.io/app/get-started/why-cypress')
        cy.contains('Introduction').click()
        cy.url().should('include', '/introduction')
        cy.get('h1').should('contain', 'Introduction')
    })
})