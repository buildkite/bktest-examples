require "spec_helper"
require_relative "../cart"

RSpec.describe Cart do
  it "includes shipping in the cart total" do
    expect(Cart.total([25, 40])).to eq(75)
  end

  it "excludes shipping from a pickup order" do
    skip "Store pickup is not implemented"
  end
end
