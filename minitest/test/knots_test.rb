require_relative "test_helper"
require_relative "../wind_speed"

class WindSpeedInKnotsTest < Minitest::Test
  def test_converts_a_ten_knot_breeze_to_kilometers_per_hour
    assert_in_delta 18.52, WindSpeed.to_kilometers_per_hour(10), 0.001
  end
end
