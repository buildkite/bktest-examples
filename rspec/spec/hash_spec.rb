RSpec.describe Hash do
  it "takes the replacement value when merging a preference" do
    expect({ theme: "light", zoom: 2 }.merge(theme: "dark")).to eq({ theme: "dark", zoom: 2 })
  end

  it "preserves nested preferences when merging" do
    skip "Deep merge is not implemented"
  end
end
