#include"iostream"
#include"algorithm"
using namespace std;
int main(){
    int temp=0;
    int a[7]={5,4,40,35,3,2,12};
    int n=sizeof(a)/sizeof(a[0]);
    for(int i=1;i<n;i++){
        for( int j=i; j>=0; j--){
            if(a[j-1]>a[j]){
                swap(a[j-1],a[j]);
            }


        }
    }  
    for(int k=0 ;k<n;k++){
        cout<<a[k]<<endl;
    }  

return 0;
}