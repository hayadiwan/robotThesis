import csv
import numpy as np


nodes_lst = []
# Code from: https://www.programiz.com/python-programming/reading-csv-files
def read_csv(fileName):
	with open(fileName, 'r') as csvfile:
		reader = csv.DictReader(csvfile)
		for row in reader:
			nodes_lst.append(dict(row))
	csvfile.close()

def convert(width=3, height=1.8):
	original_width = float((get_max("x") * 1.1))
	original_height = float((get_max("y") * 1.1))
	
	x_positions = []
	y_positions = []

	for node in nodes_lst:
		x = int(node.get("x"))
		y = int(node.get("y"))
		print("Original")
		print(x,y)
		new_x = round((float(x)/original_width)*(float(width))-(float(width)/2.0), 2)
		new_y = round((-float(y)/original_height)*(float(height))+(float(height)/2.0), 2)

		x_positions.append(new_x)
		y_positions.append(new_y)

		print("converted")
		print(new_x,new_y)

	return x_positions, y_positions

def get_max(target):
	max_target = 0	

	for node in nodes_lst:
		x = int(node.get(target))
		if(max_target < x):
			max_target = x

	return max_target

def get_all_positions():
	x_positions = convert()[0]
	y_positions = convert()[1]
	z_positions = np.zeros(len(x_positions), dtype=int)

	x_positions_str = " ".join(str(i) for i in x_positions)
	y_positions_str = " ".join(str(i) for i in y_positions)
	z_positions_str = " ".join(str(i) for i in z_positions)

	result = "{}; {}; {}".format(x_positions_str, y_positions_str, z_positions_str)

	return result

def output(fileName):
	read_csv(fileName)
	return get_all_positions()
	
def main():
    print(output("test_nodes.csv"))


if __name__ == '__main__':
    main()