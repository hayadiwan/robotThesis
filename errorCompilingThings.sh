# !/bin/bash

#goes through rand1, rand2, rand3
#if you want to add folders keep same naming convention and increase for loop upper bound
for counter in {1..3} #NOTE THIS LINE IS 1-3 BUT IF YOU INCLUDE POLYGON IT SHOULD BE 1-6
do
	#swaps from rand1-3 to polygon 1-3
	if [[ $counter -gt 3 ]]
	then
		randomOrNotFilename="polygon"$counter
	else
		randomOrNotFilename="rand"$counter
	fi

	index=1
	#get best edge under one undirected frameworks
	while read f; do 
		filename1=$"rmseCorrect_graph"$index".csv"
		filename2=$"errorDist_graph"$index".csv"
		filename3=$"rmseDist_graph"$index".csv"

		directory=n$1/$randomOrNotFilename/_graph$index

		python sortErrorProperly.py $filename1 $1 $directory 1 
		python sortErrorProperly.py $filename2 $1 $directory 0 
		python sortErrorProperly.py $filename3 $1 $directory 0 

		let "index+=1"
	done < n$1/n$1.txt

	directory="n$1/$randomOrNotFilename"

	#get best edge across all graphs (still under one random point)
	python sortErrorProperly.py bestRMSECorrect.csv $1 $directory 1
	python sortErrorProperly.py besterrors.csv $1 $directory 0
	python sortErrorProperly.py bestrmse.csv $1 $directory 0
done

directory="n$1"

#get best edge across all random points
python sortErrorProperly.py bestRMSECorrect.csv $1 $directory 1
python sortErrorProperly.py besterrors.csv $1 $directory 0
python sortErrorProperly.py bestrmse.csv $1 $directory 0
