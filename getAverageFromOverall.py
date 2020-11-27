import sys

directory = sys.argv[1]
filename = sys.argv[2]
N = int(sys.argv[3])

if "average" in filename:
	keyword = "averages"
elif "error" in filename: 
	keyword = "errors"
elif "rmse" in filename:
	keyword = "rmse"

fileAndDir = directory + "/" + filename
with open(fileAndDir) as file:
    content = file.readlines()

content = [x.strip() for x in content]

# if fileAndDir == "n5/polygon4/_graph1/averageDist_graph1.csv":
# 	print(content)

# print(fileAndDir)
# index = content.index("OVERALL:")

# for i in content:
# 	if "OVERALL:" in i:
# 		index = content.index(i)
		# if fileAndDir == "n5/polygon4/_graph1/averageDist_graph1.csv":
		# 	print(index)

indices = [i for i, s in enumerate(content) if 'OVERALL:' in s]
index = indices[0]
# print("ind", indices)

dictBest = {}

for i in range (index + 1, index + N + 1):
	splitLine = content[i].split(",")

	for key in splitLine:
		if "edge" in key:
			if key in dictBest:
				dictBest[key]+=1
			else:
				dictBest[key] = 0

maxVal = -1
maxEdge = ""

for key in dictBest:
	if dictBest[key] > maxVal:
		maxVal = dictBest[key]
		maxEdge = key

splitDir = directory.split("/")

index = -1

for i in content:
	if keyword in i and maxEdge in i:
		index = content.index(i)
		tempMax = i

if int(sys.argv[4]) == 0:
	fileMatrix = open(splitDir[0] + "/" + splitDir[1] + "/" + "best" + keyword + ".csv", "a")
	addString = splitDir[2] + " " + splitDir[1] + " " + maxEdge + ":\n"
elif int(sys.argv[4]) == 1:
	fileMatrix = open(splitDir[0] + "/" + "best" + keyword + ".csv", "a")
	addString = "_" + maxEdge + "\n"

fileMatrix.write("\n" + keyword + " for " + addString)

if int(sys.argv[4]) < 2:
	for i in range (index + 1, index + N + 1):
		splitLine = content[i].split(",")

		for j in splitLine:
			fileMatrix.write(j + ",")
		fileMatrix.write("\n")
	fileMatrix.write("\n")

if int(sys.argv[4]) == 0:
	edgeString = maxEdge + "," + splitDir[1] + "," + splitDir[2]
	# index = content.index(keyword + " for " + maxEdge + ":")
	findString = keyword + " for " + maxEdge + ":"
	indices = [i for i, s in enumerate(content) if findString in s]
	index = indices[0]
else:
	# index = content.index(keyword + " for _" + maxEdge)
	findString = keyword + " for _" + maxEdge
	indices = [i for i, s in enumerate(content) if findString in s]
	index = indices[0]
	splittempMax = tempMax.split("_")
	edgeString = splittempMax[1]

tempCount = 0

fileTemp = open(fileAndDir, "a")

fileTemp.write("\nBEST EDGE:\n")
fileTemp.write(edgeString)
