def parking_fee(hours):
    return min(hours * 4, 18)


def spaces_remaining(capacity, occupied):
    return max(capacity - occupied, 0)
