def solution(players, m, k):
    answer = 0
    
    server_dict = {}
    
    #서버를 열게되면 dict에 서버의수:5 로 저장해서 시간이 지날때마다 하나씩 밸류값 감소
    #밸류가 0이 되면 dict에서 삭제
    for i in range(24):
        for x in list(server_dict.keys()):
            server_dict[x][1] -= 1
            if server_dict[x][1] == 0:
                del server_dict[x]
    
        Tempsum = sum(v[0] for v in server_dict.values())
        required = players[i] // m
        need = required - Tempsum
        
        if need > 0:
            answer += need
            server_dict[i] = [need, k]

    #게임 이용자의 수가 m명 이상이 되면 user%m개의 서버 필요
    #서버를 증설해야한다면 dict의 key값들을 다 합해서 모자란 개수만큼 증설
    #증설할때마다 count+=1
    return answer

#m명 늘어날 때마다 서버 1대 추가 필요
#m명 미만이면 서버 증설 필요없음
#n*m <= -- < (n + 1)*m 이면 최소 n대
#서버는 k시간 운영 후 반납

