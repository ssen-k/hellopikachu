def triple(x):
    return x * 3
def solution(numbers):
    
    dict = list(map(str, numbers))
    
    dict.sort(key = triple, reverse = True)
    answer = "".join(dict)
    if answer[0] == "0":
        return "0"

    
    return answer
