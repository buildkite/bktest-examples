require "spec_helper"
require_relative "../kite_shop_cart"

RSpec.describe KiteShopCart do
  it "adds the prices of the two kites in the cart" do
    expect(KiteShopCart.subtotal([25, 40])).to eq(65)
  end
end
