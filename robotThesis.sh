#!/bin/bash

pip3 install networkx

mkdir n$1

for counter in {1..6}
do
	python graphyGraph.py $1

	if [[ $counter -gt 3 ]]
	then
		python nonRandomSimulations.py $1
		python createInitialConditions.py $1 $counter "1"
		randomOrNotFilename="polygon"$counter
	else
		python generate3randompoints.py $1
		python createInitialConditions.py $1 $counter "0"
		randomOrNotFilename="rand"$counter
	fi

	mkdir $randomOrNotFilename
	count=0
	existing="none"
	complete=0
	while read p; do
	  # echo $p
	  thirdString=""
	  filename="${p/.csv/$thirdString}"
	  mkdir $filename

	  python "convertToYed.py" $1 $p
	  python "robotarium_python_simulator/lf.py" $1 $p

	  touch done.txt

	  while [ ! -s done.txt ]; do
		echo $p
		python "robotarium_python_simulator/moveTogether.py" $1 $p
	  done

	  rm done.txt

	  # python "robotarium_python_simulator/moveTogether.py" $1 $p

	  python "robotarium_python_simulator/finalCorrectPos.py" $1 $p

	  # cutString="${p:18:7}"
	  # echo "birthday-091216-pics" | cut -d'-' -f 2
	  cutString="_"$(echo $p | cut -d'_' -f 3)
	  # SUBSTR=$(echo $STR | cut -d'-' -f 2)

	  # echo $cutString

	  mkdir $cutString

	  # echo $cutString
	  python "printErrorResults.py" distances.csv correctPos.csv $p $1 $cutString

	  mv $p $filename
	  mv correctPos.csv $filename
	  mv lfPos.csv $filename
	  mv togetherPos.csv $filename
	  mv distances.csv $filename

	  secondString=".graphml"
	  mv "${p/.csv/$secondString}" $filename

	  mv $filename $randomOrNotFilename

	  let "count+=1"
	done < Filenames$counter.txt

	index=1
	while read f; do 
		cutString=_graph$index

		python "sortErrorResults.py" averageDist$cutString.csv $1
		python "sortErrorResults.py" errorDist$cutString.csv $1
		python "sortErrorResults.py" rmseDist$cutString.csv $1
		python "sortErrorResults.py" rmseCorrect$cutString.csv $1
		mv rmseCorrect$cutString.csv $cutString
		mv averageDist$cutString.csv $cutString
		mv errorDist$cutString.csv $cutString
		mv rmseDist$cutString.csv $cutString
		mv $cutString $randomOrNotFilename

		let "index+=1"
	done < n$1.txt

	mv $randomOrNotFilename n$1
	mv Filenames$counter.txt n$1
done

mv "n"$1".txt" n$1
mv edges.csv n$1
