#include<iostream>
#include<vector>
using namespace std;
class Node{
public:
    int data;
    Node* left;
    Node* right;
    Node(int val){
        data = val;
        left = right = NULL;
    }
};
Node* insert(Node* root,int val){
    if(root == NULL){
        return new Node(val);
    }
    if(root->data > val){
        root->left = insert(root->left,val);   
    } else if (root->data < val){
        root->right = insert(root->right, val);
    }
    return root;
}
//preorder


void preorder(Node* root){
    if (root == NULL){
        return ;
    }
    cout<< root->data<< " ";
    preorder(root->left);
    preorder(root->right);
}

// inorder
void inorder(Node* root){
    if(root == NULL){
        return ;
    }
    inorder(root->left);
    cout<< root->data<<" ";
    inorder(root->right);

}
// postorder
void postorder(Node* root){
    if(root == NULL){
        return ;
    }
    postorder(root->left);
    
    postorder(root->right);
    cout<< root->data<< " ";

}

int main(){
    vector<int> Values={50,30,787,98,52,65,74,85,32,41,85,46,97,85,45,84,634};
    Node* root=NULL;
    for(int val: Values){
        root = insert(root,val);
    }
    cout<<"preorder";
    preorder(root);
    cout<<endl;
    cout<<"inorder";
    inorder(root);
    cout<<endl;
    cout<<"postorder";
    postorder(root);
    cout<<endl;



    return 0;
}