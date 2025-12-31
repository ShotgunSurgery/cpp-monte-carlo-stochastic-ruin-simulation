#include <fstream>
#include <iostream>
#include <random>

using namespace std;

int main() {
  // model definition (rules of the world), time horizon, payoff asymetry
  int initial_amount = 100, gain = 5, loss = -6, max_rounds = 1000, current_amount = initial_amount, run_id = 1, no_of_universe = 10000, last_survived_round = 1000;
  // try 50, 50
  double probablity_of_heads = 0.51; // having an advantage alone isn't enough
  std::mt19937 rng(random_device{}());

  bernoulli_distribution coin(probablity_of_heads);
  // for loop here but try with thread pool for testing latancy
  ofstream database("../database/collected_data.csv");
  if (!database.is_open()) {
    cout << "Database error" << endl;
  }
  // we intend to calculate what happens in a 1000 parallel universes, in each when a man enters a casino and plays this game what happens
  // with him we are intreadted only in his net gain or loss
  for (int j = 0; j < no_of_universe; ++j, ++run_id, current_amount = initial_amount, last_survived_round = 1000) {
    for (int i = 1; i <= max_rounds; ++i) {
      if (current_amount <= 0) {
        last_survived_round = i;
        break;
      }
      bool outcome = coin(rng);
      if (outcome) {
        current_amount += gain;
      } else
        current_amount += loss;
    }
    database << run_id << "," << current_amount << "," << last_survived_round << "," << (current_amount <= 0) << "\n";
  }
  database.close();
  return 0;
}
