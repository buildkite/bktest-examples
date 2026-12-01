require "spec_helper"
require_relative "../kite_shop_cart"

RSpec.describe KiteShopCart do
  it "ships a 100-dollar kite order for free" do
    expect(KiteShopCart.total([60, 40])).to eq(100)
  end
end
