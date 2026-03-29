// #include <iostream>
// #include <vector>
// using namespace std;
// class Node{
// public:
//     int data;
//     Node* left ;
//     Node* right;
    
//      Node(int val){
//         data = val;
//         left = right = NULL;
//     }
// };

// static int i =-1;
// Node* buildtree(vector<int>& preorder){
    
//     if(i >= preorder.size() || preorder[i] == -1){
//         i++;
//         return NULL;
//     }

//     Node* root =new Node(preorder[i++]);
//     root->left = buildtree(preorder);
//     root->right = buildtree(preorder);
//     return root; 
// }

// void preorder(Node* root){
//     if (root == NULL){
//         return ;
//     }
//     cout<< root->data<< " ";
//     preorder(root->left);
//     preorder(root->right);
// }

// // inorder
// void inorder(Node* root){
//     if(root == NULL){
//         return ;
//     }
//     inorder(root->left);
//     cout<< root->data<<" ";
//     inorder(root->right);

// }
// // postorder
// void postorder(Node* root){
//     if(root == NULL){
//         return ;
//     }
//     postorder(root->left);
    
//     postorder(root->right);
//     cout<< root->data<< " ";

// }

// int main() {
//     vector<int> preorder={1,2,3,4,5,6,7,8,65,43,98,2,6,13,35,-134 ,-43,-2};
//     Node* root = NULL;
//     for(int val : preorder){
//         root = preorder(root);
//     }
//     cout<<"inorder";
//     inorder(root);
//     cout<<endl;
//     cout<<"postorder";
//     postorder(root);
//     cout<<endl;
//     return 0;
// }
  #include <iostream>
#include <vector>
using namespace std;

class Node {
public:
    int data;
    Node* left;
    Node* right;

    Node(int val) {
        data = val;
        left = right = NULL;
    }
};

Node* buildtree(vector<int>& values, int &i) {
    if (i >= values.size() || values[i] == -1) {
        i++;
        return NULL;
    }

    Node* root = new Node(values[i++]);
    root->left = buildtree(values, i);
    root->right = buildtree(values, i);
    return root;
}

void preorder(Node* root) {
    if (root == NULL) return;
    cout << root->data << " ";
    preorder(root->left);
    preorder(root->right);
}

void inorder(Node* root) {
    if (root == NULL) return;
    inorder(root->left);
    cout << root->data << " ";
    inorder(root->right);
}

void postorder(Node* root) {
    if (root == NULL) return;
    postorder(root->left);
    postorder(root->right);
    cout << root->data << " ";
}

int main() {
    // renamed vector to values
    vector<int> values = {50,30,787,98,52,65,74,85,32,41,85,46,97,85,45,84,634};
    int i = 0;
    Node* root = buildtree(values, i);

    cout << "Preorder: ";
    preorder(root);
    cout << endl;

    cout << "Inorder: ";
    inorder(root);
    cout << endl;

    cout << "Postorder: ";
    postorder(root);
    cout << endl; 

    return 0;
}
