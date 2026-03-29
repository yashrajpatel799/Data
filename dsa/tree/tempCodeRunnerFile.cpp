#include<iostream>
#include<vector>
using namespace std;
class Node{
    int data;
    Node* left ;
    Node* right;
    public:
      void Node(int val){
        data = val;
        left = right = NULL;
    }
};

static int i =-1;
Node* buildtree(vector<int>& preorder){
    i++;
    if(preorder[i]==-1){
        return NULL;
    }

    Node* root =new Node(preorder[i]);
    root->left = buildtree(preorder);
    root->right = buildtree(preorder);
    return root;
}

    int main(){
        vector<int> preorder={1,2,3,4,5,6,7,8,65,43,98,2,6,13,35,-134 ,-43,-2};
        Node* root=buildtree(preorder);
        if (root->)
        cout<< left->data;
        cout<< right->data;
        return 0;
    }