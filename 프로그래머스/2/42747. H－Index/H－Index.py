def solution(citations):
    answer = 0
    
    citations.sort(reverse = True)
    count = 0
    
    for i in range(len(citations)):
        if citations[i] >= count + 1:
            count += 1
        else:
            break
      

    return count