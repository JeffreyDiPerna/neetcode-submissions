class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        output = []
        firstIndex = 0
        secondIndex = 1
        first = numbers[0]
        second = numbers[1]
        found = False

        while found == False:
            if first + second == target:
                output.append(firstIndex + 1)
                output.append(secondIndex + 1)
                break
            elif (first + second) > target or secondIndex == len(numbers) - 1:
                firstIndex = firstIndex + 1
                first = numbers[firstIndex]
                secondIndex = firstIndex + 1
                second = numbers[secondIndex]
            else:
                secondIndex = secondIndex + 1
                second = numbers[secondIndex]

        return output            


