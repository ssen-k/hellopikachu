def solution(people, limit):
    answer = 0
    n = len(people)
    people.sort()
    left = 0
    right = n - 1
    OnBoat = [False] * n
    count = 0
    
    while left <= right:
        if people[right] + people[left] <= limit and OnBoat[right] == False and OnBoat[left] == False:
            OnBoat[right], OnBoat[left] = True, True
            count += 1
            left += 1
            right -= 1
        else:
            OnBoat[right] = True
            count += 1
            right -= 1
    
    return count