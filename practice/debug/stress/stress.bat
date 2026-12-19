@echo off
rem Stress test on Windows: run sol and brute on random tests until their answers differ.
g++ -std=c++17 -O2 sol.cpp -o sol.exe || exit /b
g++ -std=c++17 -O2 brute.cpp -o brute.exe || exit /b
g++ -std=c++17 -O2 gen.cpp -o gen.exe || exit /b
for /l %%i in (1,1,100000) do (
    gen.exe %%i > in.txt
    sol.exe < in.txt > out.txt
    brute.exe < in.txt > ok.txt
    fc out.txt ok.txt > nul
    if errorlevel 1 (
        echo differs on test %%i
        echo --- input
        type in.txt
        echo --- sol
        type out.txt
        echo --- brute
        type ok.txt
        exit /b
    )
)
echo all 100000 tests agree
