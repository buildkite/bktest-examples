require_relative "../kite_lesson"

RSpec.describe KiteLesson do
  context "when adults and children book together" do
    it "charges the child rate for the younger students" do
      expect(KiteLesson.total(2, 3)).to eq(63)
    end
  end

  it "applies a school group rate to a flying lesson" do
    skip "The flying school has not approved rates for school groups"
    expect(KiteLesson.total(1, 12)).to eq(90)
  end
end
