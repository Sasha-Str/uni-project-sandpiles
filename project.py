import numpy as np
# Size of playing field; could be updated to have input
nrows = 3
ncols = 3

field = np.zeros((nrows,ncols))

# Dropping sand
i = 0
while i < 4 * nrows * ncols:
    X = np.random.randint(0,nrows)
    Y = np.random.randint(0,ncols)
    field[X,Y] = field[X,Y] + 1
    #To keep track of potential topples 
    tpple = [X, Y]
    
    # toppling behaviour 
    while len(tpple) > 0:
        if field[tpple[0],tpple[1]] < 4:
            del tpple[:2]
        else: 
            field[tpple[0],tpple[1]] = field[tpple[0],tpple[1]] - 4
            if tpple[0] != 0:
                field[tpple[0]-1,tpple[1]] = field[tpple[0]-1,tpple[1]] + 1
                tpple.extend([tpple[0]-1, tpple[1]])
            if tpple[0]!= nrows-1:
                field[tpple[0]+1,tpple[1]] = field[tpple[0]+1,tpple[1]] + 1
                tpple.extend([tpple[0]+1, tpple[1]])
            if tpple[1]!= 0:
                field[tpple[0],tpple[1]-1] = field[tpple[0],tpple[1]-1] + 1
                tpple.extend([tpple[0], tpple[1]-1])
            if tpple[1]!= ncols-1:
                field[tpple[0],tpple[1]+1] = field[tpple[0],tpple[1]+1] + 1
                tpple.extend([tpple[0], tpple[1]+1])
            del tpple[:2]
        #print(field)
        #print(tpple)
    i = i+1

print(field)