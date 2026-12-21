class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        n = len(people)
        l, r = 0, n - 1
        ans = 0
        while l <= r:
            total_weight = people[l] + people[r]
            if total_weight <= limit:
                l += 1
                r -= 1
            else:
                r -= 1
            ans += 1
        return ans