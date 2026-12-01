public struct GustReading {
    public init() {}

    public func peakSpeed(steady: Int, increase: Int) -> Int { steady + increase }
    public func speedAfterGust(peak: Int, drop: Int) -> Int { peak - drop }
}
