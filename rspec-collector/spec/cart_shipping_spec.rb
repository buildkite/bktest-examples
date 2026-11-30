require "spec_helper"
require_relative "../cart"

RSpec.describe Cart do
  context "when calculating shipping" do
    it "waives cart shipping at the free-shipping threshold" do
      expect(Cart.shipping(100)).to eq(0)
    end

    it "charges for cart shipping below the threshold" do
      expect(Cart.shipping(99)).to eq(10)
    end
  end
end
