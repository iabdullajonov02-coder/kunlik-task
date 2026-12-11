from collections import Counter


def rearrange_by_frequency(nums: list[int]) -> list[int]:
    freq = Counter(nums)
    # 1-kalit: chastota kamayish tartibida, 2-kalit: qiymat o'sish tartibida
    return sorted(nums, key=lambda x: (-freq[x], x))


print(rearrange_by_frequency([4, 5, 6, 5, 4, 3, 4]))
# Kutilgan natija: [4, 4, 4, 5, 5, 3, 6]
print(rearrange_by_frequency([1, 1, 2, 2, 3]))
# Kutilgan natija: [1, 1, 2, 2, 3]
