require_relative "../../ticket"

Given("school group pricing is not available yet") do
  skip_this_scenario("School group pricing is not implemented")
end

When("a visitor aged {int} buys a ticket") do |age|
  @price = Ticket.price(age)
end

Then("the ticket costs {int} dollars") do |price|
  raise "Expected ticket price #{price}, got #{@price}" unless @price == price
end
