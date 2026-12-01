module KiteLesson
  def self.total(adults, children)
    adults * 18 + children * 9
  end

  def self.places_available?(requested, remaining)
    requested.positive? && requested <= remaining
  end
end
