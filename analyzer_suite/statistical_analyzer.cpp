#include <fstream>
#include <iostream>
#include <sstream>
using namespace std;

int main() {
  int total = 0, ruined = 0;
  string line;
  ifstream data("../database/collected_data.csv");
  if (!data.is_open()) {
    cout << "Error opening file" << endl;
  }
  while (getline(data, line)) {
    stringstream ss(line);
    string feild;
    for (int i = 0; i < 4; ++i) {
      getline(ss, feild, ','); // iterate till you hit 3rd argument and put those chars into feild
    }
    int is_ruined = stoi(feild);
    total++;
    if (is_ruined)
      ruined++;
  }
  cout << "fraction of people who went bankruptcy playing this gamble despite having an edge = " << static_cast<double>(ruined) / total << "\n";
}
