class Solution(object):
    def relativeSortArray(self, arr1, arr2):
        result = []
        for num in arr2:
            count = arr1.count(num)
            for i in range(count):
                result.append(num)
                arr1.remove(num)
        result.extend(sorted(arr1))
        return result        
