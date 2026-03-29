#include <iostream>
using namespace std;

int main() {
    int n = 5;

    cout << "Table using ++j (Pre-Increment)" << endl;

    for (int j = 1; j <= 10; ++j) {
        cout << n << " x " << j << " = " << n * j << endl;
    }

    return 0;
}
