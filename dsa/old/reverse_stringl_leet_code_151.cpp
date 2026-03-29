class Solution {
public:
    vector<int> spiralOrder(vector<vector<int>>& mat) {
        int m=mat.size(),n=mat[0].size();
        int sr=0,er=m-1,sc=0,ec=n-1;
        vector<int> ans;
        while(sr <= er && sc <=ec){
            for(int j=sc; j<ec;j++ ){
                ans.puch_back(mat[sr][j]);

            }
            for(int i=sr+1;i<er;i++){
                ans.push_back(mat[i][ec]);
            }
            for(int j=ec-1;j>sc,j--){
                ans.push_back(mat[er][j]);
            }
            for(int i=er-1;i>st;i--){
                ans.puch_back(mat[i][sc]);
            }
            sr++,sc++,er--,ec--;
        }
        
    }
};