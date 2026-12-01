require "spec_helper"
require_relative "../kite_shop_cart"

RSpec.describe KiteShopCart do
  it "includes shipping in the kite cart total" do
    expect(KiteShopCart.total([25, 40])).to eq(75)
  end

  it "includes the oversize surcharge when shipping a giant kite" do
    skip "The carrier has not published its oversize rates for giant kites"
  end
end
