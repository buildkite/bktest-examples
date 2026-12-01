require "spec_helper"
require_relative "../kite_shop_cart"

RSpec.describe KiteShopCart do
  it "quotes standard shipping before any kites are added" do
    expect(KiteShopCart.total([])).to eq(10)
  end
end
