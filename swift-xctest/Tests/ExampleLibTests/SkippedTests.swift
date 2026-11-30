import XCTest

final class SkippedTests: XCTestCase {
    func testSkipsExampleLibraryMultiplication() throws {
        throw XCTSkip("This example only implements addition and subtraction")
    }
}
