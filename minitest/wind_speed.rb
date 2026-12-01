module WindSpeed
  def self.to_kilometers_per_hour(knots)
    knots * 1.852
  end

  def self.to_knots(kilometers_per_hour)
    kilometers_per_hour / 1.852
  end
end
