require_relative "../../festival_ticket"

When("a visitor aged {int} buys a festival ticket") do |age|
  @price = FestivalTicket.price(age)
end

Then("the ticket costs {int} dollars") do |price|
  raise "Expected ticket price #{price}, got #{@price}" unless @price == price
end
