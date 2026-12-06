def solution(picks, minerals):
    answer = 0
    maxv = sum(picks) * 5
    minerals = minerals[:maxv]
    cnt_mine = []
    
    for i in range(0, len(minerals), 5):
        mine_group = minerals[i:i+5]
        dia = mine_group.count("diamond")
        iron = mine_group.count("iron")
        stone = mine_group.count("stone")
        cnt_mine.append([dia, iron, stone])
        
    cnt_mine.sort(key = lambda x: x[0]*25 + x[1]*5 + x[2], reverse = True)
    
    for dia, iron, stone in cnt_mine:
        if picks[0] > 0:
            picks[0] -= 1
            answer += dia + iron + stone
        elif picks[1] > 0:
            picks[1] -= 1
            answer += dia * 5 + iron + stone
        elif picks[2] > 0:
            picks[2] -= 1
            answer += dia * 25 + iron * 5 +stone
    
    
    return answer

#광물을 5개씩 묶어
#가장 피로도가 큰 묶음을 찾아서 배정
#최솟값 내기