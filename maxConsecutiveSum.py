from bisect import bisect_right


def calculateMaximumConsecutiveSum(k, segment):
    MOD = 10**9 + 7
    segment.sort()

    starts = []
    prefix = [0]

    for left, right, money in segment:
        starts.append(left)
        prefix.append(prefix[-1] + (right - left + 1) * money)

    def get_sum(x):
        i = bisect_right(starts, x) - 1

        if i < 0:
            return 0

        left, right, money = segment[i]
        return prefix[i] + (min(x, right) - left + 1) * money

    max_money = 0

    for left, right, money in segment:
        total = get_sum(left + k - 1) - get_sum(left - 1)
        max_money = max(max_money, total)

        start = max(1, right - k + 1)
        total = get_sum(start + k - 1) - get_sum(start - 1)
        max_money = max(max_money, total)

    return max_money % MOD


if __name__ == "__main__":
    test_cases = [
        (5, [[1, 4, 2], [6, 6, 5], [7, 7, 7], [9, 10, 1]], 16),
        (3, [[1, 10, 5]], 15),
        (1, [[1, 3, 2], [5, 7, 10]], 10),
        (10, [[1, 2, 3], [4, 5, 2]], 10),
        (3, [[1, 2, 5], [3, 4, 10]], 25),
        (2, [[100, 200, 7]], 14),
        (10**9, [[1, 10**9, 10**6]], 993000007),
        (5, [[1, 1, 10], [100, 100, 20]], 20),
    ]

    for i, (k, segment, expected) in enumerate(test_cases, 1):
        result = calculateMaximumConsecutiveSum(k, segment)

        status = "PASSED" if result == expected else "FAILED"

        print(f"Test {i}: {status}")
        print(f"  Expected: {expected}")
        print(f"  Actual:   {result}")