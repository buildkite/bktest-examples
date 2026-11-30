require_relative "../seat_booking"

RSpec.describe SeatBooking do
  context "when pricing a mixed booking" do
    it "charges less for child seats" do
      expect(SeatBooking.total(2, 3)).to eq(63)
    end
  end

  it "applies a school group rate" do
    skip "School group rates are awaiting finance approval"
    expect(SeatBooking.total(1, 12)).to eq(90)
  end
end
