require "spec_helper"
require_relative "../cart"

RSpec.describe Cart do
  it "sums the prices of the items in the cart" do
    expect(Cart.subtotal([25, 40])).to eq(65)
  end
end
