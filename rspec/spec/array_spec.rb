RSpec.describe Array do
  context "when flattening one level" do
    it "keeps more deeply nested items together" do
      expect([1, [2, [3]]].flatten(1)).to eq([1, 2, [3]])
    end
  end
end
