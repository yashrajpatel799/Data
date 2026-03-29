// #include<iostream>
// #include<vector>
// using namespace std;
// class solution{
// public:
//     bool issafe(vector<string> &board, int row ,int col,int n ) {
        
//         for(int j=0;j<n; j++) {
//             if(board[row][j]) == 'Q')
//                 return false;
//         }
//         for(int i=0;i<n;i++) {
//             if(board[i][col] == 'Q'){
//                 return false;
//             }

//         }
//         for(int i=row, j = col;i>=0 && j>=0; i--, j--) {
//             if(board[i][j] == 'Q') {
//                 return false;
//             }
//         }
//         for(int i=row, j = col;i>=0 && j<=0; i--, j++) {
//             if(board[i][j] == 'Q') {
//                 return false;
//             }
//         }
//         return true; 

//     }
    
//     void nqueen(vector<string> &board, int row,int n ,vector<vector<int>> &ans) {
//         if(row == n) {
//             ans.push_back({board});
//             return;
//         }
//         for(int j=0;j<n;j++) {
//             if(issafe(board, row, j, n)) {
//                 board[row][j] ='Q';
//                 nqueen(board , row+1, n ,ans);
//                 board[row][i] = '.'
//             }     
//         }

//     }
//     vector<vector<string>> solvenqueen(int n) {
//         vector<vector<string>> ans;
//         vector<string> board( n, string(n, '.'));

//         nqueen (board, 0, n, ans);
//         return ans;
//     }

// };
// int main(){
//     solution s;
//     int

//     return0;
// }
#include <iostream>
#include <vector>
using namespace std;

class Solution {
public:
    bool isSafe(vector<string> &board, int row, int col, int n) {
        // Check row
        for (int j = 0; j < n; j++) {
            if (board[row][j] == 'Q')
                return false;
        }

        // Check column
        for (int i = 0; i < n; i++) {
            if (board[i][col] == 'Q')
                return false;
        }

        // Check upper-left diagonal
        for (int i = row, j = col; i >= 0 && j >= 0; i--, j--) {
            if (board[i][j] == 'Q')
                return false;
        }

        // Check upper-right diagonal
        for (int i = row, j = col; i >= 0 && j < n; i--, j++) {
            if (board[i][j] == 'Q')
                return false;
        }

        return true;
    }

    void nQueen(vector<string> &board, int row, int n, vector<vector<string>> &ans) {
        if (row == n) {
            ans.push_back(board);
            return;
        }

        for (int j = 0; j < n; j++) {
            if (isSafe(board, row, j, n)) {
                board[row][j] = 'Q';
                nQueen(board, row + 1, n, ans);
                board[row][j] = '.'; // backtrack
            }
        }
    }

    vector<vector<string>> solveNQueens(int n) {
        vector<vector<string>> ans;
        vector<string> board(n, string(n, '.'));
        nQueen(board, 0, n, ans);
        return ans;
    }
};

int main() {
    Solution s;
    int n = 3;
    vector<vector<string>> solutions = s.solveNQueens(n);

    for (const auto &sol : solutions) {
        for (const auto &row : sol) {
            cout << row << endl;
        }
        cout << "-----" << endl;
    }

    return 0;
}