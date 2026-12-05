from collections import deque
def solution(numbers, target):
    answer = 0
    n = len(numbers)
    
    que = deque([(0, 0)])
    while que:
        now, index = que.popleft()
        if index == n:
            if now == target:
                answer += 1
            continue
                
        tempSum1 = now + numbers[index]
        tempSum2 = now - numbers[index]
        que.append([tempSum1, index+1])
        que.append([tempSum2, index+1])
            
    
    return answer