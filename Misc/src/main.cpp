#include <iostream>
#include <string>
#include <sstream>
#include <fstream>
#include "utils/misc/fileio.hpp"
#include <unordered_map>
#include <vector>
#include "utils/math/constants.hpp"

std::vector<int> SplitLines(const std::string& buf) {
    std::vector<int> lines;
    std::string current;
    for (char c : buf) {
        if (c == '\n') {
            lines.push_back(std::stoi(current));
            current.clear();
        } else {
            current += c;
        }
    }

    return lines;
}

constexpr int Position(const char x) {
    switch (x)
    {
    case 'r':
        return 0;
    case 'o':
        return 1;
    case 'y':
        return 2;
    case 'g':
        return 3;
    case 'b':
        return 4;
    case 'v':
        return 5;
    default:
        return 0;
    }
}

int Dist(char from, char to) {
    int dist = Position(to) - Position(from);

    if (dist < 0) {
        dist = 6 + dist;
    }
    
    return (dist == 0) ? 6 : dist;
}

int ComputeDistance(const std::string& program) {
    int dist = 0;
    char last = 'r';

    for (int i = 0; i < program.size(); i++) {
        char current = program[i];
        int travelled = Dist(last, current);
        dist += travelled;
        last = current;
    }

    return dist;
}

std::string LongestProgram(std::string program) {
    std::string newProgram = "r";
    while (program.size() > 0) {
        int highestDist = NEG_INF;
        int highestDistIndex = -1;

        for (int j = 0; j < program.size(); j++) {
            char to = program[j];
            int dist = Dist(newProgram[0], to);
            if (dist > highestDist) {
                highestDist = dist;
                highestDistIndex = j;
            }
        }

        newProgram.push_back(program[highestDistIndex]);

        program[0] = program[highestDistIndex];
        program.erase(program.begin()+highestDistIndex);
    }

    newProgram.erase(newProgram.begin());
    return newProgram;
}

int main() {
    std::ifstream file("input.data");
    std::stringstream ss;
    ss << file.rdbuf();
    file.close();

    std::cout << "Program: " << ss.str() << ", Dist: " << ComputeDistance(ss.str()) << "\n";
    auto longestProgram = LongestProgram(ss.str());
    std::cout << "Longest program: " << longestProgram << ", Dist: " << ComputeDistance(longestProgram) << "\n";
}
