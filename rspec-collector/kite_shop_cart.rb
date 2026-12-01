module KiteShopCart
  def self.subtotal(prices)
    prices.sum
  end

  def self.shipping(subtotal)
    subtotal >= 100 ? 0 : 10
  end

  def self.total(prices)
    subtotal = subtotal(prices)
    subtotal + shipping(subtotal)
  end
end
