class TimeMap:

    def __init__(self):
        self.hashMap = {}
        return None

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.hashMap:
            self.hashMap[key].append([timestamp, value])
            return None
        else:
            self.hashMap[key] = [[timestamp, value]]
            return None

    def get(self, key: str, timestamp: int) -> str:
        left = 0
        if key not in self.hashMap:
            return ''
        arry = self.hashMap[key]
        right = len(arry) - 1
        middle = (left + right) // 2
        while left <= right:
            middle = (left + right) // 2
            if arry[middle][0] == timestamp:
                return arry[middle][1]
            elif arry[middle][0] > timestamp:
                right = middle - 1
            elif arry[middle][0] < timestamp:
                left = middle + 1
        if arry[middle][0] < timestamp:
            return arry[middle][1]
        elif arry[middle-1 ][0] < timestamp:
            return arry[middle-1][1]
        else:
            return ''