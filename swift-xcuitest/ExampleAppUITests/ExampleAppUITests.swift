import XCTest

final class LaunchTests: XCTestCase {
    func testShowsTheStatusWhenTheAppOpens() {
        let app = XCUIApplication()
        app.launch()

        XCTAssertTrue(app.staticTexts["status"].waitForExistence(timeout: 5))
    }
}

final class StatusTests: XCTestCase {
    func testShowsTheAppTitleInTheStatus() {
        let app = XCUIApplication()
        app.launch()

        XCTAssertEqual(app.staticTexts["status"].label, "Swift XCUITest example")
    }
}
