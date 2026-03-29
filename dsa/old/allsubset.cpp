// #include<iostream>
// #include<vector>
// using namespace std;

// void subset(vector<int>& arr, vector<int>& ans,int i){
//     if(i==arr.size()){
//         for(int val : ans){
//             cout << val <<" ";
//             }
//             cout << endl ;
//             return;
//     }
//     ans.push_back(arr[i]);
//     subset(arr, ans, i+1);
//     ans.pop_back();
//     subset(arr ,ans ,i+1);     
// }
// int main(){
//     vector<int> arr={1,2,3};
//     vector<int> ans;
//     subset( arr, ans, 0);
//     return 0;
// }
// 78 leetcode
#include<iostream>
#include<vector>
using namespace std;

void getAllSubsets(vector<int>& arr, vector<int>& ans,int i, vector<vector<int>>& allsubsets){
    if(i==arr.size()){
       allsubsets.push_back({ans});
            return;
    }
    ans.push_back(arr[i]);
    getAllSubsets(arr, ans, i+1,allsubsets);
    ans.pop_back();
    int idx=i+1;
    while(idx<arr.size() && arr[idx]==arr[idx-1]){
        idx++;
    }
    getAllSubsets(arr ,ans ,idx,allsubsets);     
}
vector<vector<int>> subsets(vector<int>& arr){
    vector<vector<int>> allsubsets;
    vector<int> ans;
    
    getAllSubsets(arr,ans,0,allsubsets);
    return allsubsets;
}

    int main() {
    vector<int> n = {1, 2, 3};
    vector<vector<int>> result = subsets(n);

    for (const auto& subset : result) {
        cout << "[ ";
        for (int val : subset) {
            cout << val << " ";
        }
        cout << "]" << endl;
    }

    return 0;
}
