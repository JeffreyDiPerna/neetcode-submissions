class MedianFinder:
    def __init__(self):
        # two heaps, large, small, minheap, maxheap
        # heaps should be equal size
        self.small, self.large = [], []

    def addNum(self, num: int) -> None: #here we wil add numbers to our heaps
        #Here we confirm that all values in small are smaller than all values in large
        #this will create our heaps
        if self.large and num > self.large[0]: #if the number is larger than the smallest value in large
            heapq.heappush(self.large, num) #add it to large
        else:
            #if it's not larger then the smallest value in large then it belong in small
            #we multiple the value by -1 when adding to the small heap because python only makes min heaps and we need a max heap for our smallheap to ensure our largest value is at index 0, to get around this we keep them stored as negative values so that the number of the largest magnitude stays in the correct location
            heapq.heappush(self.small, -1 * num)

        #fix uneven heaps
        #if the small heap is larger then the large heap + 1 then we need to move values around
        if len(self.small) > len(self.large) + 1:
            #we take the value from the small heap and move it to the large heap to balance
            val = -1 * heapq.heappop(self.small) #we multipel is by -1 because they are stored as negative numebrs so they need to be reverted back to fit into the minheap of the largeheap
            heapq.heappush(self.large, val)
        #when the large heap is too large
        if len(self.large) > len(self.small) + 1:
            #we remove the smallest value in the large heap which can be done with heapop
            val = heapq.heappop(self.large)
            #we must multiply is by -1 so that is can be ordered correctly with teh other vlaues in the maxheap of small
            heapq.heappush(self.small, -1 * val)

    def findMedian(self) -> float:
        #when finding the median if the heaps are different in size then we just look at the larger heap and take it's index 0 value since it will be the middle number of the total number of values. 
        #in a median if there is an odd number of values there is a middle number
        if len(self.small) > len(self.large):
            return -1 * self.small[0]
        elif len(self.large) > len(self.small):
            return self.large[0]
        #if both heaps are the same size then we take the index 0 values of both and divide by 2
        return (-1 * self.small[0] + self.large[0]) / 2.0 #we again need to multiply the value from teh small heap by -1 because it is stored as a negative number