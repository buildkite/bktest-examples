# frozen_string_literal: true

require "spec_helper"
require "active_record"

class Widget < ActiveRecord::Base
end

RSpec.describe Widget do
  before do
    ActiveRecord::Base.establish_connection(adapter: "sqlite3", database: ":memory:")
    ActiveRecord::Base.connection.create_table(:widgets) do |table|
      table.string :name, null: false
    end
  end

  after do
    ActiveRecord::Base.connection_pool.disconnect!
  end

  it "finds a widget saved in SQLite" do
    widget = Widget.create!(name: "Example widget")

    expect(Widget.find(widget.id).name).to eq("Example widget")
  end
end
