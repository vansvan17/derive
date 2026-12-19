#!/bin/bash
# Stress test: run sol and brute on random tests until their answers differ.
g++ -std=c++17 -O2 sol.cpp -o sol && g++ -std=c++17 -O2 brute.cpp -o brute && g++ -std=c++17 -O2 gen.cpp -o gen || exit 1
for ((i = 1; i <= 100000; i++)); do
    ./gen $i > in.txt
    ./sol < in.txt > out.txt
    ./brute < in.txt > ok.txt
    if ! cmp -s out.txt ok.txt; then
        echo "differs on test $i"; echo "--- input"; cat in.txt; echo "--- sol"; cat out.txt; echo "--- brute"; cat ok.txt
        exit 0
    fi
done
echo "all 100000 tests agree"
