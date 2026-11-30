import XCTest
import ExampleLib

final class PassingTests: XCTestCase {
    func testAddsExampleLibraryValues() {
        XCTAssertEqual(ExampleLib().add(1, 2), 3)
    }

    func testSubtractsExampleLibraryValues() {
        XCTAssertEqual(ExampleLib().subtract(10, 3), 7)
    }
}
