class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stackTime =[]
        hashPositions = {}
        for i, p in enumerate(position):
            hashPositions[p] = speed[i]
        for k, v in sorted(hashPositions.items(), reverse=True):
            tempTime = (target - k) / v
            if not stackTime or stackTime[-1] < tempTime:
                stackTime.append(tempTime)
        return len(stackTime)