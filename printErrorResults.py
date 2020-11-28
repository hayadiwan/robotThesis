import sys

distFile = sys.argv[1]
correcPosFile = sys.argv[2]
initConditions = sys.argv[3]
N = int(sys.argv[4])

avgFile = open("averageDist" + sys.argv[5] + ".csv", "a")
# print("averageDist" + sys.argv[5] + ".csv")
errorFile = open("errorDist" + sys.argv[5] + ".csv", "a")
rmseFile = open("rmseDist" + sys.argv[5] + ".csv", "a")

with open(initConditions) as file:
	init = file.readlines()

init = [x.strip() for x in init]

# print(init)

leader = init[init.index("Leader:")+1]
co = init[init.index("Co-leader:")+1]

with open(distFile) as file:
    distLines = file.readlines()

distLines = [x.strip() for x in distLines]

tempIndex = distLines.index("average:")
avgFile.write("averages for edge" + leader + co + ":\n")
for i in range(tempIndex+1, tempIndex + N + 1):
	splitLine = distLines[i].split(",")
	for j in splitLine:
		avgFile.write(j + ",")
	avgFile.write("\n")

avgFile.write("\n")

tempIndex = distLines.index("error:")
errorFile.write("errors for edge" + leader + co + ":\n")
for i in range(tempIndex+1, tempIndex + N + 1):
	splitLine = distLines[i].split(",")
	for j in splitLine:
		errorFile.write(j + ",")
	errorFile.write("\n")

errorFile.write("\n")

tempIndex = distLines.index("RMSE:")
rmseFile.write("rmse for edge" + leader + co + ":\n")
for i in range(tempIndex+1, tempIndex + N + 1):
	splitLine = distLines[i].split(",")
	for j in splitLine:
		rmseFile.write(j + ",")
	rmseFile.write("\n")

rmseFile.write("\n")

with open(correcPosFile) as file:
    content = file.readlines()

content = [x.strip() for x in content]

tempIndex = content.index("RMSE X VALUES:")
splitLine = content[tempIndex+1].split(",")
rmseCorrect = open("rmseCorrect" + sys.argv[5] + ".csv", "a")
rmseCorrect.write("RMSE X for edge" + leader + co + ":\n")
for i in splitLine:
	rmseCorrect.write(i + ",")
rmseCorrect.write("\n")

tempIndex = content.index("RMSE Y VALUES:")
splitLine = content[tempIndex+1].split(",")
# rmseCorrect = open("rmseCorrect.csv", "a")
rmseCorrect.write("RMSE Y for edge" + leader + co + ":\n")
for i in splitLine:
	rmseCorrect.write(i + ",")
rmseCorrect.write("\n")

tempIndex = content.index("RMSE DISTANCE VALUES:")
splitLine = content[tempIndex+1].split(",")
# rmseCorrect = open("rmseCorrect.csv", "a")
rmseCorrect.write("RMSE DISTANCE for edge" + leader + co + ":\n")
for i in splitLine:
	rmseCorrect.write(i + ",")
rmseCorrect.write("\n\n")









