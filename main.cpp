# include <iostream>
using namespace std;

double harmonic(int n ) {
    if (n==1) {
        return 1;
    }
    if (n % 2 == 0) {
        return harmonic(n-1) - 1/n ;
    }
    else {
        return harmonic(n-1) + 1/n ;
    }
}
    int main() {
        int n ;
        cout << "Please enter a number: ";
        cin >> n;
        cout << harmonic(n) << endl;
        return 0;

    }


