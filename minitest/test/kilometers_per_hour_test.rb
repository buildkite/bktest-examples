require_relative "test_helper"
require_relative "../wind_speed"

class WindSpeedInKilometersPerHourTest < Minitest::Test
  def test_converts_a_light_breeze_to_knots
    assert_in_delta 5, WindSpeed.to_knots(9.26), 0.001
  end

  def test_rejects_negative_wind_speeds
    skip "The wind meter error format has not been defined"
  end
end
