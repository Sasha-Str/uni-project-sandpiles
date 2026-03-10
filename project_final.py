import numpy as np
import matplotlib.pyplot as plt



def dropping_pattern(possible_range,drop_type=0):
    if drop_type == 0:
        coord = np.random.randint(0,possible_range)
        return coord
    if drop_type == 1:
        coord = np.random.randint(0,possible_range/2)
        return coord
    if drop_type ==2:
        coord = np.random.randint(possible_range/4,3 * possible_range/4)
        return coord
        
#boundary functions checks whether or not the topple takes place at a boundary
#(meaning a grain of sand will be lost) and applies appropriate response
def left_bdry(x,y,topplesite,board,loss_count):
    if x != 0:
        board[x-1,y] += 1
        topplesite.extend([x-1, y])
    else:
        loss_count += 1         
    return [topplesite,board,loss_count]
    
def right_bdry(x,y,topplesite,board,loss_count,rows):
    if x != rows-1:
        board[x+1,y] += 1
        topplesite.extend([x+1, y])
    else:
        loss_count += 1
    return [topplesite,board,loss_count]
    
def top_bdry(x,y,topplesite,board,loss_count):
    if y != 0:
        board[x,y-1] += 1
        topplesite.extend([x, y-1])
    else:
        loss_count += 1
    return [topplesite,board,loss_count]

def bot_bdry(x,y,topplesite,board,loss_count,cols):
    if y != cols-1:
        board[x,y+1] += 1
        topplesite.extend([x, y+1])
    else:
        loss_count += 1
    return [topplesite,board,loss_count]

def dist_calc(x,y,x0,y0,distance):
    distance = max(distance,max(x-x0,x0-x)+max(y-y0,y0-y))
    return distance
    
    

#topple function checks whether the site has enough grains of sand to topple, then
#applies the boundary functions to determine the toppling behaviour
def topple(x,y,topplesite,board,loss_count,aval,rows,cols,x0,y0,distance):
    if board[x,y] < 4:
        del topplesite[:2]
    else: 
        board[x,y] += - 4
        [topplesite,board,loss_count] = left_bdry(x,y,topplesite,board,loss_count)
        [topplesite,board,loss_count] = right_bdry(x,y,topplesite,board,loss_count,rows)
        [topplesite,board,loss_count] = top_bdry(x,y,topplesite,board,loss_count)
        [topplesite,board,loss_count] = bot_bdry(x,y,topplesite,board,loss_count,cols)
        aval += 1
        distance = dist_calc(x,y,x0,y0,distance)
        del topplesite[:2]
    return [topplesite,board,loss_count,aval,distance]

#collectdata is no longer used
def collectdata(grain_vector,mu,mu_steady,a_count,a_max,a_step,rows,cols,its,hist):
    mu_vector = grain_vector / (rows * cols)    ##SPLIT THIS INTO VECTOR DATA AND SINGLE NUMBER DATA TO
    mu = np.mean(mu_vector)                     ##TO MAKE CODING MASTER EASIER?
    mu_steady = np.mean(mu_vector[4 * rows * cols:its - 1])
    a_count = np.sum(a_step)
    a_max = np.max(a_step)
    hist = np.unique(a_step, return_counts=True)
    return [mu,mu_steady,a_count,a_max,hist]

 #showdata is no longer used
def showdata(t,mu_s,a_count,a_max,x_axis,y_axis,hist):
    print("the steady state mean number of grains on the grid is", mu_s)
    print("There were",a_count,"topples in the",t,"timesteps")
    print("The largest avalanche was",a_max,"topples")
    #print(hist)
    #plt.plot(x_axis,y_axis)
    #plt.show()


def run_sandpiles(nrows=0,ncols=0,iterations=0):

    # Size of playing field; This format allows script to be run as __main__ and also from another script
    if nrows == 0:
        nrows = int(input('How many rows?'))
    if ncols == 0:
        ncols = int(input('How many columns?'))
    if iterations == 0:
        iterations = int(input('How many timesteps?'))

    time = [i for i in range(1, iterations + 1)]
    field = np.zeros((nrows,ncols))

    
    grains_lost = 0                 #grains_lost will count how many grains of sand have fallen off the board
    grains = np.zeros(iterations)   #grains will keep track of how many grains of sand are on the board at each timestep
    aval_step = np.zeros(iterations)#aval_step will store the number of topples at each timestep for all t
    dist_step = np.zeros(iterations)#dist_step will store max distance of a topple from origin of avalanche for all t

    #create variables for data collection to allow many simulations to be run
    # mean_grains = 0                 #mean grains per tile
    # mean_grains_steady = 0          #mean grains per tile for t > 4n^2
    # aval_count = 0                  #total number of avalanches that occurred
    # max_aval = 0                    #most topples that occurred in a single timestep
    # aval_hist = 0                   #will be a histogram of size of avalanches

    # Dropping sand
    for i in range(0,iterations): 
        if (i+1) % 10000 == 0:      #for long simulations
            print(f"t = {i+1}, still going")
        
        ######CHANGES TO DROPPING TAKE PLACE HERE
        X = dropping_pattern(nrows,1)
        Y = dropping_pattern(ncols,1)
        
        
        field[X,Y] += 1
        
                #tpple is a row that keeps track of the cells which have had sand
                #dropped on them since the last timestep
        tpple = [X, Y]
        
                #aval_temp will count how many topples take place at each timestep
        aval_temp = 0
                #dist_temp will count distance to the topple furthest from starting point
        dist_temp = 0
        
        while len(tpple) > 0:       # toppling behaviour at each timestep
            x_temp = tpple[0]
            y_temp = tpple[1]
            
            [tpple,field,grains_lost,aval_temp,dist_temp] = topple(x_temp,y_temp,tpple,field,grains_lost,aval_temp,nrows,ncols,X,Y,dist_temp)
        
        grains[i] = i - grains_lost + 1         #require the +1 since python starts i at 0
        aval_step[i] = aval_temp
        dist_step[i] = dist_temp
        


    # [mean_grains,mean_grains_steady,aval_count,max_aval,aval_hist] = collectdata(grains,mean_grains,mean_grains_steady,aval_count,max_aval,aval_step,nrows,ncols,iterations,aval_hist)
    #print(field)
    #showdata(iterations,mean_grains_steady,aval_count,max_aval,time,grains,aval_hist)
    return [grains,aval_step,dist_step]       ##Only the raw data, all analysis should take place elsewhere

def main():
    
    run_sandpiles()
    
    return
    
if __name__ == "__main__":
    main()
