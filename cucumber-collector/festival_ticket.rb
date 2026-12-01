module FestivalTicket
  def self.price(age)
    return 0 if age < 5
    return 8 if age < 18

    12
  end
end
