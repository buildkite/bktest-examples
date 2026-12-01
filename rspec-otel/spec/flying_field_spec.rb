# frozen_string_literal: true

require "spec_helper"
require "active_record"

class FlyingField < ActiveRecord::Base
end

RSpec.describe FlyingField do
  before do
    ActiveRecord::Base.establish_connection(adapter: "sqlite3", database: ":memory:")
    ActiveRecord::Base.connection.create_table(:flying_fields) do |table|
      table.string :name, null: false
    end
  end

  after do
    ActiveRecord::Base.connection_pool.disconnect!
  end

  it "finds a saved flying field by ID" do
    field = FlyingField.create!(name: "Seabreeze Meadow")

    expect(FlyingField.find(field.id).name).to eq("Seabreeze Meadow")
  end
end
