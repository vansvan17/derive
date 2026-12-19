# Debugging practice

Read the chapter first: in the app, More > Coding chapters > "Find the bug fast".

## The two compile lines

Everyday (every platform):

    g++ -std=c++17 -O2 -Wall -Wextra -Wshadow a.cpp -o a

When something is wrong (Linux and Mac; on Windows see below):

    g++ -std=c++17 -g -fsanitize=address,undefined -D_GLIBCXX_DEBUG a.cpp -o a

On a Mac, `g++` is really Apple clang. There, drop `-D_GLIBCXX_DEBUG` (it does nothing) and add
`-I ../../templates/include` when you are inside this folder, so that `<bits/stdc++.h>` is found.
From `seen/` or `find/` that is:

    clang++ -std=c++17 -g -fsanitize=address,undefined -I ../../../templates/include 1.cpp -o a

On Windows (MinGW g++) the sanitizers are usually missing. Use this line instead:

    g++ -std=c++17 -g -D_GLIBCXX_DEBUG -Wall -Wextra -Wshadow a.cpp -o a

## What is here

- `seen/`  the programs from the chapter, with the bug marked in a comment. Compile each one both ways and
  compare what you see with the chapter.
- `find/`  eight short programs, each with one bug and no comment. For each: compile with the sanitizer line,
  run the "Try" line from the top of the file, read the report, fix the bug. Then check `ANSWERS.md`.
  One of the eight is not caught by any tool. Find out which, and how you would catch it.
- `stress/` a stress-test kit: `sol.cpp` (wrong), `brute.cpp` (slow and right), `gen.cpp` (random small tests),
  `stress.sh` for Linux and Mac (`bash stress.sh`), `stress.bat` for Windows. Run it, read the failing test,
  fix `sol.cpp`, run it again until it says all tests agree. On a Mac change `g++` to the clang line above.
