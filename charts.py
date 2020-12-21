import matplotlib.pyplot as plt
import numpy as np
import sys

class charts:
	'''
	N is the number of vertices
	directory is the location of position/correct position files
	'''
	def __init__(self, N, directory):
		self.N = int(N)
		self.directory = directory
		self.drawChart()

	def drawChart(self):
		#opens and reads leader follower position file (positions they were at during simulations)
		with open(self.directory + "/lfPos.csv") as f:
		    positions = f.readlines()
		positions = [x.strip() for x in positions] 

		#opens and reads correct position file (positions they should have been in)
		with open(self.directory + "/correctPos.csv") as f:
		    correct = f.readlines()
		correct = [x.strip() for x in correct] 

		#x and y coord lists for leader follower file (each robot has its own list)
		xPosLists = [[] for i in range(0, self.N)]
		yPosLists = [[] for i in range(0, self.N)]

		#x and y coord lists for correct positions file (each robot has its own list)
		xCorLists = [[] for i in range(0, self.N)]
		yCorLists = [[] for i in range(0, self.N)]

		#correctPos.csv doesn't start @ iter 0 but lfPos.csv does so there is a line reading adjustment
		adjustment = self.N + 2

		#read through both files and store all x/y coordinates from both files in lists
		for i in range(adjustment, len(positions)):
			if "iteration" in positions[i]:
				#robot label (i.e. robot0 has robotTag = 0)
				robotTag = 0
				for i in range(i+1, i+N+1):
					#splits line of csv file for lfPos.csv and correctPos.csv respectively
					splitLinePos = positions[i].split(",")
					splitLineCor = correct[i-adjustment].split(",")

					#adds x and y coordinate to respective robot lists for lfPos.csv and correctPos.csv respectively
					xPosLists[index].append(float(splitLinePos[2]))
					yPosLists[index].append(float(splitLinePos[3]))
					xCorLists[index].append(float(splitLineCor[2]))
					yCorLists[index].append(float(splitLineCor[3]))
					
					#increase robotTag @ every line (i.e. robot0 will read then next line is robot1)
					robotTag+=1

		#goes through every single robot and plots it's measured positions vs where it should be (same plot)
		#note: each robot has its own plot
		for i in range(self.N):
			plt.figure()
			plt.xlabel('x-coordinates')
			plt.ylabel('y-coordinates')
			measured = plt.plot(xPosLists[i], yPosLists[i], 'b--', label='Measured')
			correct = plt.plot(xCorLists[i], yCorLists[i], 'r--', label='Correct')
			plt.legend()
			plt.savefig(self.directory + "/robot" + str(i) + ".png")

if __name__ == '__main__':
    charts(sys.argv[1], sys.argv[2])
