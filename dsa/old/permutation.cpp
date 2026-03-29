#include <iostream>
#include <vector>
using namespace std;
class solution {
    public:
        void p(vector<int>& arr,int i,vector<vector<int>> &ans){
            if(i==arr.size()){
                ans.push_back({arr});
                return;
        }
            for(int j=i;j<arr.size();j++){
                swap(arr[i],arr[j]);
                p(arr,i + 1,ans);
                swap(arr[i],arr[j]);
        }
    }
        vector<vector<int>> per(vector<int> &arr){
            vector<vector<int>> ans;
            p(arr,0,ans);
            return ans;
    }
};    
int main(){

    vector<int> b={1,2,3};
    solution s;
    vector<vector<int>> a=s.per(a);
    for(vector<int> val:a ){
        for(int x:val){
            cout<< x <<" ";
    }
    cout<< endl;
}

    return 0;
}