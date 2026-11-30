require "spec_helper"
require_relative "../cart"

RSpec.describe Cart do
  it "charges shipping on an empty cart" do
    expect(Cart.total([])).to eq(10)
  end
end
