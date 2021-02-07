# !/bin/bash

#go through each set of points (3 random, 3 polygonal)
for counter in {1..3}
do
	#rand1,2,3 / polygon4,5,6
	if [[ $counter -gt 3 ]]
	then
		randomOrNotFilename="polygon"$counter
	else
		randomOrNotFilename="rand"$counter
	fi

	#navigates to folder (i.e. n1/rand1)
	cd "finishedSim/n$1/$randomOrNotFilename"
	# cd "n$1/$randomOrNotFilename"

	count=0

	#goes through all directories and identifies initial condition folders
	for d in */ ; do
		if [[ $count == 0 ]]; then
			cd .. 
			cd ..
			cd ..
			let "count+=1"
		fi
		#goes into initial condition folder and changes graph diameter and creates charts for each directed graph
		if [[ $d == *"initialCond"* ]]; then
			cutString=$(echo $d | cut -d'/' -f 1)
			echo $cutString

			#converts percent error to RMSE
			python3 errorToRMSE.py distances.csv $1 "finishedSim/n$1/$randomOrNotFilename/$cutString"

			#writes iterations taken to separate file
			python3 writeIterToFile.py "finishedSim/n$1/$randomOrNotFilename/$cutString"
	    fi
	done
done
