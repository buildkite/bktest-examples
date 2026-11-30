require_relative "../../ticket"

When("a visitor aged {int} buys a ticket") do |age|
  @price = Ticket.price(age)
end

Then("the ticket costs {int} dollars") do |price|
  raise "Expected ticket price #{price}, got #{@price}" unless @price == price
end
