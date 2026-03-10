

import numpy as np
import matplotlib.pyplot as plt
import csv
import project_final as codelib

#scipy


    #Will save timestep data to csv files with an appropriate file name - includes grid size and number of iterations
def gatherdata(     
    rows,           
    cols,
    simul_count,
    its
):
    for i in range(0,simul_count):
        print(f"running analysis no. {i+1} of {simul_count}")
        grains_temp = np.zeros(its[i])
        aval_temp = np.zeros(its[i])
        distance_temp = np.zeros(its[i])
        [
           grains_temp,
           aval_temp,
           distance_temp
        ] = codelib.run_sandpiles(
            rows[i],
            cols[i],
            its[i]
        )
        with open("totalgrains_at_each_timestep_" + str(rows[i]) + "_" + str(cols[i]) + "_" + str(its[i]) + "_.csv", mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(grains_temp)
        with open("avalanches_at_each_timestep_" + str(rows[i]) + "_" + str(cols[i]) + "_" + str(its[i]) + "_.csv", mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(aval_temp)
        with open("distance_at_each_timestep_" + str(rows[i]) + "_" + str(cols[i]) + "_" + str(its[i]) + "_.csv", mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(distance_temp)
    return 




# [mean_grains_per_tile,mean_grains_per_tile_steady,total_topple_count,largest_avalanche,avalanche_size_frequency_distribution] = codelib.run_sandpiles(5,5,500)
def run_analysis(row_list=0,col_list=0,iterations_list=0):
    if row_list==0:
        row_list = [3,5,10,20,50,100]
        # row_list = [2,5,10,20,50,100]
    if col_list==0:
        col_list = [3,5,10,20,50,100]
        # col_list = [4,10,20,40,100,200]
    if len(row_list) != len(col_list):
        return print("len(row_list) != len(col_list)")
    else: simulation_count = len(row_list)
    if iterations_list==0:
        iterations_list = [5 * row_list[i] * col_list[i] for i in range(0,simulation_count)]


    gatherdata(
        row_list,
        col_list,
        simulation_count,
        iterations_list
        )


def main():
    
    run_analysis()
    
    return
    
if __name__ == "__main__":
    main()
