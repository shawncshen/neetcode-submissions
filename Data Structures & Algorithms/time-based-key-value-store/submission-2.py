class TimeMap:

    def __init__(self):
        self.my_dict = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.my_dict:
            self.my_dict[key] = [(value, timestamp)]
        else:
            self.my_dict[key].append((value, timestamp))
        
    def get(self, key: str, timestamp: int) -> str:
        if key not in self.my_dict:
            return ""
        records = self.my_dict[key]
        left = 0
        right = len(records) - 1
        result = ""
        while left <= right:
            middle = (left + right) // 2
            if records[middle][1] == timestamp:
                return records[middle][0]
            elif records[middle][1] > timestamp:
                right = middle - 1
            else:
                result = records[middle][0]
                left = middle + 1
        return result

        
