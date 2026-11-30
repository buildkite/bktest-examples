require "minitest/autorun"
require_relative "test_helper"
require_relative "../temperature"

class FahrenheitConversionTest < Minitest::Test
  def test_converts_below_freezing_to_celsius
    assert_equal(-10, Temperature.to_celsius(14))
  end

  def test_rejects_temperatures_below_absolute_zero
    skip "Absolute-zero validation is not implemented"
  end
end
