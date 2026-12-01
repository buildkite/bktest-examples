require_relative "../../kite_rental"

Given("tandem kite rentals are awaiting instructor approval") do
  skip_this_scenario("The instructor has not approved the tandem kite rental period")
end

Then("a display kite can be rented for {int} days") do |days|
  raise "Expected a #{days}-day rental" unless KiteRental.rental_days(true) == days
end

Then("a rental kite returned {int} days late costs {int} cents") do |days, fee|
  raise "Expected a #{fee}-cent late fee" unless KiteRental.late_fee(days) == fee
end
