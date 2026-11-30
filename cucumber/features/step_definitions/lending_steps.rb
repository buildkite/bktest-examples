require_relative "../../lending"

Given("museum pass lending is disabled until partner sign-off") do
  skip_this_scenario("Museum pass lending is waiting for partner sign-off")
end

Then("the reference copy can be borrowed for {int} days") do |days|
  raise "Expected a #{days}-day loan" unless Lending.loan_days(true) == days
end

Then("a library book returned {int} days late costs {int} cents") do |days, fee|
  raise "Expected a #{fee}-cent late fee" unless Lending.late_fee(days) == fee
end
