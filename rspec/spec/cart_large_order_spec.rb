require "spec_helper"
require_relative "../cart"

RSpec.describe Cart do
  it "ships a large cart order for free" do
    expect(Cart.total([60, 40])).to eq(100)
  end
end
