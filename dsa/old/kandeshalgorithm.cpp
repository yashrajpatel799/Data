#include<iostream>
using namespace std;
int main(){
    // to print sub arrayr of the give no.
    int n=5;
    int arr[5]={1,2,3,4,5};
    for( int st=0; st<5; st++){
        for (int end=st; end<n; end++){
            for (int i=st; i<=end; i++){
                cout<<arr[i];
            }
            cout<<" ";
        }
        cout<<endl;
    }

return 0;
}