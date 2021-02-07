import matplotlib.pyplot as plt
import numpy as np
import sys

class diamVsRMSDCharts:
	def __init__(self, N):
		self.N = int(N)
		
		#walks through error file and creates charts for each of the 5 error types
		self.createCharts("finishedSim/n" + str(self.N) + "/Ranking/bestAvgRmseCorrectListRanking.csv")
		self.createCharts("finishedSim/n" + str(self.N) + "/Ranking/OnlyEdges/bestAvgErrorRmseOnlyEdgesListRanking.csv")
		self.createCharts("finishedSim/n" + str(self.N) + "/Ranking/OnlyEdges/bestAvgRmseOnlyEdgesListRanking.csv")
		self.createCharts("finishedSim/n" + str(self.N) + "/Ranking/EdgeAndNonEdge/bestAvgErrorRmseListRanking.csv")
		self.createCharts("finishedSim/n" + str(self.N) + "/Ranking/EdgeAndNonEdge/bestAvgRmseListRanking.csv")

	def createCharts(self, directory):
		with open(directory) as f:
		    content = f.readlines()
		content = [x.strip() for x in content] 

		#identifies name of file to write too
		if "Correct" in directory:
			filename = "rmseCorrect"
		elif "Error" in directory:
			filename = "rmseError"
		else:
			filename = "rmse"

		if "Only" in directory:
			filename+="OnlyEdge.png"
		else:
			filename+=".png"

		rmsdValues = []
		diamValues = []

		for i in range (len(content)):
			#if at even spot in content we are looking at edge name (not RMSD value)
			if i%2 == 0:
				splitLine = content[i].split(":")[0].split(" ")
				initialCondFile = "initialCond_" + splitLine[4] + splitLine[2] + "_" + splitLine[3][-1]
				initialCondDirectory = "finishedSim/n" + str(self.N) + "/" + splitLine[3] + "/" + initialCondFile + "/" + initialCondFile + ".csv"

				#reads in and cleans initial condition file
				with open(initialCondDirectory) as f:
					init = f.readlines()
				init = [x.strip() for x in init] 
				init = [x.replace(",", "") for x in init]

				#gets diameter of observed graph from initialCond file
				diam = int(init[init.index("Graph Diameter:") + 1])

				#adds diameter value to end of list
				diamValues.append(diam)
			else:
				#if at odd spot in content just add float RMSD value to end of list
				rmsdValues.append(float(content[i]))

		#generate random set of colors to use
		colors = np.random.rand(len(rmsdValues))

		#plot RMSD vs diameter
		plt.ylabel('Diameter')
		plt.xlabel('RMSD')

		plt.ylim(0, 10)

		plt.scatter(rmsdValues, diamValues, c=colors)
		plt.savefig("finishedSim/n" + str(self.N) + "/" + filename)

		plt.close('all') 

if __name__ == '__main__':
    diamVsRMSDCharts(sys.argv[1])