def solution(n, w, num):
    answer = 0
    
    box = []
    if n%w == 0:
        rows = n//w
    else:
        rows = n//w + 1
    
    for i in range(rows):
        row = []
        for i in range(w):
            row.append(0)
        box.append(row)
    
    box_num = 1
    for i in range(rows):
        for x in range(w):
                if box_num <= n:
                    box[i][x] = box_num
                    box_num += 1
                else:
                    box[i][x] = 0
                
    for i in range(rows):
        if i%2 != 0:
            box[i].reverse()
            
    for i in range(rows):
        for x in range(w):
            if box[i][x] == num:
                target_index = x 
                
    for i in range(rows):
        if box[i][target_index] >= num:
            answer += 1
    

    #쭉 배열로 나열하고,
    #아래에서 짝수번째 배열은 거꾸로
    #num이 저장된 배열을 찾아서
    #그 칸에서 num보다 같거나 큰경우 count
    
    return answer