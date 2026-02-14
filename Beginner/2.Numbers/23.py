distance = 490

t_min = 7 

t_sec = t_min*60

def speed(distance, t_sec) :
 return int(distance / t_sec)

print(speed(distance,t_sec))

