
import numpy as np
import matplotlib.pyplot as plt
import csv
import glob

def extract_simul_params(file_name): #returns rows, columns and number of iterations
    print("processing " + file_name)
    file_split = file_name.split("_")
    file_rows = int(file_split[4])
    file_cols = int(file_split[5])
    file_t = int(file_split[6])
    return [file_rows,file_cols,file_t]

def extract_data(file_name): #returns a list of integers
    with open(file_name, newline="") as csvfile:
        csvreader = csv.reader(csvfile)
        for row in csvreader:
            data = row
    for i in range(len(data)):
        data[i] = int(float(data[i]))
    data = np.array(data)
    return data

def sort_indices(x_values,*args):
    sorted_indices = np.argsort(x_values)
    x_values = np.array(x_values)
    x_values = x_values[sorted_indices]
    yield x_values
    for arg in args:
        arg = np.array(arg)
        arg = arg[sorted_indices]
        yield arg

def remove_zeroes(rows,cols,data):
    all_nonzero = data[data != 0]
    steady = data[4 * rows * cols:]
    steady_nonzero = steady[steady != 0]
    return [all_nonzero,steady_nonzero]

def generate_histogram(filename,steady_state_only=False,rows=0,cols=0):
    data = extract_data(filename)
    [rows_temp,cols_temp,t_temp] = extract_simul_params(filename)
    if steady_state_only is True:
        data = data[4 * rows * cols:]
    data = data[data != 0]
    hist = np.unique(data,return_counts=True)
    return [hist,rows_temp,cols_temp,t_temp]
    
    


def extract_mean_data():
    string = "*totalgrains*.csv"
    file_list = glob.glob(string)
    
    rows = []
    cols = []
    timesteps = []
    mean = []
    mean_steady = []
    
    for file_name in file_list:
        
        [rows_temp,cols_temp,t_temp] = extract_simul_params(file_name)
        file_data = extract_data(file_name)
        
        rows.append(rows_temp)
        cols.append(cols_temp)
        timesteps.append(t_temp)
        mean.append(np.mean(file_data) / (rows_temp * cols_temp) )
        mean_steady.append( np.mean( file_data[4 * rows_temp * cols_temp:] ) / (rows_temp * cols_temp) )
        
    (rows, cols, timesteps, mean, mean_steady) = sort_indices(rows, cols, timesteps, mean, mean_steady)
    return [rows, cols, timesteps, mean, mean_steady]


def extract_aval_data():
    string = "*avalanches*.csv"
    file_list = glob.glob(string)
    
    rows = []
    cols = []
    timesteps = []
    mean_aval = []
    mean_aval_steady = []
    median_aval = []
    median_aval_steady = []
    max_aval = []
    
    for file_name in file_list:
        
        [rows_temp,cols_temp,t_temp] = extract_simul_params(file_name)
        file_data_raw = extract_data(file_name)
        [file_data,file_data_steady] = remove_zeroes(rows_temp,cols_temp,file_data_raw)
        
        rows.append(rows_temp)
        cols.append(cols_temp)
        timesteps.append(t_temp)
        mean_aval.append(np.mean(file_data))
        mean_aval_steady.append(np.mean(file_data_steady))
        median_aval.append(np.median(file_data))
        median_aval_steady.append(np.median(file_data_steady))
        max_aval.append(np.max(file_data))
        
    (rows, cols, timesteps, mean_aval, mean_aval_steady, median_aval, median_aval_steady, max_aval
    ) = sort_indices(rows, cols, timesteps, mean_aval, mean_aval_steady, median_aval, median_aval_steady, max_aval)
    return [rows, cols, timesteps, mean_aval, mean_aval_steady, median_aval, median_aval_steady, max_aval]
    
def extract_distance_data():
    string = "*distance*.csv"
    file_list = glob.glob(string)
    
    rows = []
    cols = []
    timesteps = []
    mean_len = []
    mean_len_steady = []
    median_len = []
    median_len_steady = []
    max_dist = []
    
    for file_name in file_list:
        
        [rows_temp,cols_temp,t_temp] = extract_simul_params(file_name)
        file_data_raw = extract_data(file_name)
        [file_data,file_data_steady] = remove_zeroes(rows_temp,cols_temp,file_data_raw)
        rows.append(rows_temp)
        cols.append(cols_temp)
        timesteps.append(t_temp)
        mean_len.append(np.mean(file_data))
        mean_len_steady.append(np.mean(file_data_steady))
        median_len.append(np.median(file_data))
        median_len_steady.append(np.median(file_data_steady))
        max_dist.append(np.max(file_data))
    
    (rows, cols, timesteps, mean_len, mean_len_steady, median_len, median_len_steady, max_dist
    ) = sort_indices(rows, cols, timesteps, mean_len, mean_len_steady, median_len, median_len_steady, max_dist)
    return [rows, cols, timesteps, mean_len, mean_len_steady, median_len, median_len_steady, max_dist]

def present_mean_data(row_vctr,col_vctr,mu_total,mu_steady):
    grid_size = np.zeros(len(row_vctr))
    for i in range(0,len(row_vctr)):
        grid_size[i] = row_vctr[i] * col_vctr[i]
    plt.figure()
    plt.plot(grid_size,mu_total,".",label="Mean over all time steps")
    plt.plot(grid_size,mu_steady,".",label="Mean only over statistically stationary state")
    # plt.plot(np.log(row_vctr),mu_total,".",label="Mean over all time steps")
    # plt.plot(np.log(row_vctr),mu_steady,".",label="Mean only over statistically stationary state")
    plt.xlabel("Grid size (tiles)")
    plt.ylabel("Mean grains of sand per tile")
    plt.title("Mean grains per tile vs grid size")
    # plt.xlabel("log of lattice length (tiles)")
    # plt.ylabel("Mean grains of sand per tile")
    # plt.title("Mean grains per tile vs log of lattice length")
    plt.legend()
    plt.show()

def present_aval_data(row_vctr,col_vctr,mu,mu_s,median,median_s,max_vctr):
    grid_size = np.zeros(len(row_vctr))
    for i in range(0,len(row_vctr)):
        grid_size[i] = row_vctr[i] * col_vctr[i]
    plt.figure()
    plt.plot(grid_size,mu,label="Mean over all time steps")
    plt.plot(grid_size,mu_s,label="Mean only over statistically stationary state")
    plt.xlabel("Grid size (tiles)")
    plt.ylabel("Mean avalanche size")
    plt.title("Mean avalanche size vs grid size") 
    plt.legend()
    
    plt.figure()
    plt.plot(grid_size,median,label="Median over all time steps")
    plt.plot(grid_size,median_s,label="Median only over statistically stationary state")
    plt.xlabel("Grid size (tiles)")
    plt.ylabel("Median avalanche size")
    plt.title("Median avalanche size vs grid size")
    plt.legend()
    
    
    
    
    plt.figure()
    plt.plot(grid_size,max_vctr)
    plt.xlabel("Grid size (tiles)")
    plt.ylabel("Largest avalanche")
    plt.title("Size of largest avalanche vs grid size")
    
    plt.show()

def present_distance_data(row_vctr,col_vctr,mu,mu_s,median,median_s,max_vctr):
    grid_size = np.zeros(len(row_vctr))
    for i in range(0,len(row_vctr)):
        grid_size[i] = row_vctr[i] * col_vctr[i]
    plt.figure()
    # plt.plot(grid_size,mu,label="Mean over all time steps")
    # plt.plot(grid_size,mu_s,label="Mean only over statistically stationary state")
    plt.plot(row_vctr,mu,label="Mean over all time steps")
    plt.plot(row_vctr,mu_s,label="Mean only over statistically stationary state")
    plt.xlabel("Grid size (tiles)")
    plt.ylabel("Mean avalanche distance travelled")
    plt.title("Mean avalanche distance travelled vs grid size") 
    plt.legend()
    
    plt.figure()
    plt.plot(grid_size,median,label="Median over all time steps")
    plt.plot(grid_size,median_s,label="Median only over statistically stationary state")
    plt.xlabel("Grid size (tiles)")
    plt.ylabel("Median avalanche distance travelled")
    plt.title("Median avalanche distance travelled vs grid size")
    plt.legend()
    
    
    
    
    plt.figure()
    plt.plot(grid_size,max_vctr)
    plt.xlabel("Grid size (tiles)")
    plt.ylabel("Largest distance travelled by an avalanche")
    plt.title("Largest distance travelled by an avalanche vs grid size")
    
    plt.show()


def plot_topple_histogram(hist,rows,cols):
    logx = np.log(hist[0])
    logy = np.log(hist[1])
    
    i = 0
    while i != -1:
        if hist[0][i] == i+1:
            i += 1
        else:
            first_zero = i
            i = -1
    
    x_fit = logx[0:first_zero]
    y_fit = logy[0:first_zero]
    
    plt.figure()
    plt.plot(hist[0],hist[1])
    plt.xlabel("Avalanche size")
    plt.ylabel("Frequency")
    plt.title(f"Frequency of avalanches by size ({rows} x {cols} grid)")
    
    
    plt.figure()
    plt.plot(logx,logy,".")
    plt.xlabel("Natural logarithm of avalanche size")
    plt.ylabel("Natural logarithm of frequency")
    plt.title(f"Logarithm of frequency vs logarithm of avalanche size \n({rows} x {cols} grid)")
    
    # line = np.polyfit(logx,logy,1)
    # plt.plot(logx,np.poly1d(line)(logx),label=f"line of best fit given by \ny = {'%.3f'%line[0]}x + {'%.3f'%line[1]}")
    line = np.polyfit(x_fit,y_fit,1)
    plt.plot(logx,np.poly1d(line)(logx),label=f"line of best fit given by \ny = {'%.3f'%line[0]}x + {'%.3f'%line[1]}")

    plt.legend()
    
    # plt.show()
    return line[0]

def plot_distance_histogram(hist,rows,cols):
    logx = np.log(hist[0])
    logy = np.log(hist[1])
    
    i = 0
    while i != -1 and i < len(hist[0]):
        if hist[0][i] == i+1:
            i += 1
            first_zero = i

        else:
            i = -1
    
    x_fit = logx[0:first_zero]
    y_fit = logy[0:first_zero]
    
    
    plt.figure()
    plt.plot(hist[0],hist[1])
    plt.xlabel("Avalanche length")
    plt.ylabel("Frequency")
    plt.title(f"Length of avalanches by size ({rows} x {cols} grid)")
    
    
    plt.figure()
    plt.plot(logx,logy,".")
    plt.xlabel("Natural logarithm of avalanche length")
    plt.ylabel("Natural logarithm of frequency")
    plt.title(f"Logarithm of frequency vs logarithm of avalanche length ({rows} x {cols} grid)")
    # line = np.polyfit(x_fit,y_fit,1)
    # plt.plot(logx,np.poly1d(line)(logx),label=f"line of best fit given by \ny = {'%.3f'%line[0]}x + {'%.3f'%line[1]}")
    # plt.legend()
    
    
    # plt.show()
    # return line[0]


def plot_topple_hists():
    string = "*avalanches*.csv"
    file_list = glob.glob(string)
    
    gradients = []
    row_list = []
    
    for file_name in file_list:
        [histogram,rows_temp,cols_temp,t_temp] = generate_histogram(file_name)
        grad_temp = plot_topple_histogram(histogram,rows_temp,cols_temp)
        row_list.append(rows_temp)
        gradients.append(grad_temp)
    [row_list,gradients] = sort_indices(row_list,gradients)
    print(gradients)
    plt.show()

def plot_length_hists():
    string = "*distance*.csv"
    file_list = glob.glob(string)
    
    gradients = []
    row_list = []
    
    for file_name in file_list:
        [histogram,rows_temp,cols_temp,t_temp] = generate_histogram(file_name)
        grad_temp = plot_distance_histogram(histogram,rows_temp,cols_temp)
        row_list.append(rows_temp)
        gradients.append(grad_temp)
    [row_list,gradients] = sort_indices(row_list,gradients)
    print(gradients)
    plt.show()

def plot_grains(filename):
    [rows_temp,cols_temp,t_temp] = extract_simul_params(filename)
    data = extract_data(filename)
    plt.figure()
    plt.plot([i for i in range(t_temp)],data)
    plt.xlabel("Time elapsed")
    plt.ylabel("Grains on lattice")
    plt.title(f"Grains of sand on the lattice at time t\n({rows_temp} x {cols_temp} grid)")
    plt.show()



def mean_data():
    [row_list, col_list, iteration_list, mean_list, mean_s_list] = extract_mean_data()
    present_mean_data(row_list, col_list, mean_list, mean_s_list)


def topple_data():
    [row_list, col_list, iteration_list, mean_aval_list, mean_aval_s_list, median_aval_list, median_aval_s_list, max_aval_list] = extract_aval_data()
    present_aval_data(row_list, col_list, mean_aval_list, mean_aval_s_list, median_aval_list, median_aval_s_list, max_aval_list)
    
    plot_topple_hists()

#ONE HISTOGRAM ONLY
# [histogram,rows,cols,its] = generate_histogram("avalanches_at_each_timestep_20_20_2000_.csv")
# plot_topple_histogram(histogram,rows,cols)

def length_data():
    [row_list, col_list, iteration_list, mean_len_list, mean_len_s_list, median_len_list, median_len_s_list, max_dist_list] = extract_distance_data()
    present_distance_data(row_list, col_list, mean_len_list, mean_len_s_list, median_len_list, median_len_s_list, max_dist_list)
    
    plot_length_hists()

#ONE HISTOGRAM ONLY
# histogram = generate_histogram("distance_at_each_timestep_20_20_2000_.csv")
# plot_distance_histogram(histogram)




mean_data()
# topple_data()
# length_data()
# plot_grains("totalgrains_at_each_timestep_50_50_12500_.csv")