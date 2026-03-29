#include<isostream>
using namespace std;
int decimaltobinary(int n){
    int a;
    int b;
    while(n>0){
        a=n%2;
        b/=10;

    }
}
class Solution {
public:
    long long largestSquareArea(vector<vector<int>>& bottomLeft, vector<vector<int>>& topRight) {
             int n= bottomleft.size();
             int maxside =0;
             for(int i=0; i<n ; i++){
                for(int j=i+1; j<n; j++){
                    int trx = min(topRight[i][0],topRight[j][0]);
                    int blx = max(bottomLeft[i][0],bottomLeft[j][0]);

                    int width = trx -blx;
                    int Try = min(topRight[i][0],topRight[j][0]);
                    int Bry = max(bottomLeft[i][0],bottomLeft[j][0]);
                    int height =Try - Bry;

                    int side = min(width ,height);
                    maxside=max(maxside,side);
                }
             }
             return 1LL*maxside;
        }
    
};