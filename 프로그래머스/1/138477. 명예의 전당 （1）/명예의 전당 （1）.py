def solution(k, score):
    answer = []
    n = len(score)
    tempMY = []
    
    for i in range(n):
        if i < k:
            tempMY.append(score[i])
        else:
            tempMY.append(score[i])
            tempMY.sort(reverse = True)
            del tempMY[k]
        answer.append(min(tempMY))
            
    return answer