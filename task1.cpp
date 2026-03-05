
#include <iostream>
using namespace std;

int main() {
    int number;
    cout << "Please enter a positive integer greater than 1: ";
    cin >> number;
    int steps = 0;
    cout << number;
    while (number != 1) {
        if (number % 2 == 0) {

            number = number / 2;
        } else {

            number = number * 3 + 1;
        }

        cout << " -> " << number;
        steps++;
    }
    cout << "\nTotal steps: " << steps << endl;

    return 0;
}