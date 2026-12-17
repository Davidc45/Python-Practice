#Title: Hashable keys

d = {}
d[(1,2)] = "ok"     #Tuple Workds
#d[[1,2]] = "ERROR"   #TypeError: unhashable type: List
d[tuple(sorted("cab"))] = 1  #converts first, then use