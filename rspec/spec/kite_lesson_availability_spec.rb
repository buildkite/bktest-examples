require_relative "../kite_lesson"

RSpec.describe KiteLesson do
  it "allows a booking for the last two lesson places" do
    expect(KiteLesson.places_available?(2, 2)).to be(true)
  end
end
