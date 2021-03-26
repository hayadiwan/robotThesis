import matplotlib.pyplot as plt
import numpy as np
import sys

class diamVsRMSDCharts:
	def __init__(self, N):
		self.N = int(N)
		# self.avgValues = np.zeros(10)

		directory1 = "/Ranking/bestAvgRmseCorrectListRanking.csv"
		directory2 = "/Ranking/OnlyEdges/bestAvgErrorRmseOnlyEdgesListRanking.csv"
		directory3 = "/Ranking/OnlyEdges/bestAvgRmseOnlyEdgesListRanking.csv"
		directory4 = "/Ranking/EdgeAndNonEdge/bestAvgErrorRmseListRanking.csv"
		directory5 = "/Ranking/EdgeAndNonEdge/bestAvgRmseListRanking.csv"
		directory6 = "/errorListList.csv"
		directory7 = "/errorListOnlyEdgesList.csv"

		tempList = [directory1, directory2, directory3, directory4, directory5]
		# tempList = [directory6, directory7]

		#walks through error file and creates charts for each of the 5 error types
		for j in tempList:
			self.createCharts("finishedSim/n" + str(self.N) + j)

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
		avgValues = np.zeros(10)
		numFormations = np.zeros(10)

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
				numFormations[diam-1]+=1
			else:
				#if at odd spot in content just add float RMSD value to end of list
				rmsdValues.append(float(content[i]))

				avgValues[diamValues[-1]-1]+=float(content[i]) 


		sumVal = 0
		totalFormations = 0
		for i in range (len(avgValues)):
			size = len(diamValues)

			avgValues[i] = avgValues[i]/size
			sumVal+=avgValues[i]

			totalFormations+=numFormations[i]

		sumVal = sumVal / 9

		print(directory)
		print(np.array(avgValues))
		# print(sumVal)
		print(np.array(numFormations))
		# print(diamValues)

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
