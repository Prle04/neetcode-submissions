class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []
        stack.append(0)
        for i in range(1,len(temperatures)):
            if temperatures[stack[-1]] >= temperatures[i]:
                stack.append(i)
                continue
            while stack and temperatures[stack[-1]] < temperatures[i]:
                idx = stack.pop()
                result[idx] = i - idx
            stack.append(i)
        return result
                

            
