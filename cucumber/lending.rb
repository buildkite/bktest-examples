module Lending
  def self.loan_days(reference_copy)
    reference_copy ? 0 : 21
  end

  def self.late_fee(days_overdue)
    [days_overdue, 0].max * 25
  end
end
