module KiteRental
  def self.rental_days(display_kite)
    display_kite ? 0 : 21
  end

  def self.late_fee(days_overdue)
    [days_overdue, 0].max * 25
  end
end
