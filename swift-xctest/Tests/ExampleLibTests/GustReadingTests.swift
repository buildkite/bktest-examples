import XCTest
import ExampleLib

final class GustReadingTests: XCTestCase {
    func testPeakIncludesTheGustIncrease() {
        XCTAssertEqual(GustReading().peakSpeed(steady: 12, increase: 5), 17)
    }

    func testSpeedFallsAfterTheGust() {
        XCTAssertEqual(GustReading().speedAfterGust(peak: 20, drop: 6), 14)
    }
}
