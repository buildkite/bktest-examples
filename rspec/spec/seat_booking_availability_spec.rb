require_relative "../seat_booking"

RSpec.describe SeatBooking do
  it "allows a booking for the last two seats" do
    expect(SeatBooking.available?(2, 2)).to be(true)
  end
end
