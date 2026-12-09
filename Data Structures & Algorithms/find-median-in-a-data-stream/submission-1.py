class MedianFinder:

    def __init__(self):
        self.arr = []

    def addNum(self, num: int) -> None:
        self.arr.append(num)

    def findMedian(self) -> float:
        self.arr = sorted(self.arr)
        n = len(self.arr)

        if n == 0:
            return None
        elif n % 2 != 0:
            return self.arr[n//2]
        else:
            l = n//2
            return (self.arr[l-1] + self.arr[l])/2