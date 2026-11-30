require "minitest/autorun"
require_relative "test_helper"
require_relative "../temperature"

class CelsiusConversionTest < Minitest::Test
  def test_converts_room_temperature_to_fahrenheit
    assert_equal 68, Temperature.to_fahrenheit(20)
  end
end
