#include <iostream>                                            
#include <vector>
#include <queue>
using namespace std;
class Node{
public:
    int data;
    Node* left;
    Node* right;
    Node(int val){
        data = val;
        left=right=NULL;
    }
};
static int i=-1;
Node* buildtree(vector<int>& preorder){
    i++;
    if(preorder[i] == -1){
        return NULL;
    }

    Node* root= new Node(preorder[i]);
    root->left = buildtree(preorder);
    root->right = buildtree(preorder);
    return root;
}
// root left right
void preorder1(Node* root){
    if(root==NULL){
        return;
    }
    cout << root->data <<" ";
    preorder1(root->left);
    preorder1(root->right);
}
// left root right
void inorder(Node* root){
    if(root == NULL){
        return;
    }
    inorder(root->left);
    cout << root->data <<" ";
    
    inorder(root->right);
}
//left root right
void postorder(Node* root){
    if(root == NULL){
        return;
    }
    postorder(root->left);
    postorder(root->right);
    cout << root->data <<" "; 
}
// level order transval
void level(Node* root){
    queue<Node*> q;
    q.push(root);
    q.push(NULL);
    while(!q.empty()){
        Node* curr= q.front();
        
        q.pop();
        if(curr == NULL){
            if(!q.empty()){
                cout<<endl;
                q.push(NULL);
                continue;
            }else{
                break;
            }
        }


        cout<< curr->data<<" ";
        if(curr->left!=NULL){
            q.push(curr->left);

        }
        if(curr->right!=NULL){
            q.push(curr->right);
        }
    }    
    cout << endl;

}
// heiight of node
int hieght(Node* root){
    if(root == NULL){
        return 0;
    }
    int lefth = hieght(root->left);
    int righth=  hieght(root->right);
    return lefth + righth + 1 ;

}
//count
int sum (Node* root){
    if(root == NULL){
        return 0;
    }
    int lsum = sum(root->left);
    int Rsum = sum(root->left);
    return lsum + Rsum + root->data;
}

int main(){
    vector<int> preorder ={1,2,-1,-1,3,4,-1,-1,5,-1,-1};
    Node* root = buildtree(preorder);
    cout<< root-> data<<endl;
    cout << root->left->data <<endl;
    cout << root->right->data <<endl;
    // preorder1(root);
    // cout << endl;
    // inorder(root);
    // cout << endl;
    // postorder(root);
    // cout << endl;
    // level(root);
    // cout <<endl;
    // cout<< "hieght of tree:" <<hieght(root)<< endl;
    // cout << "sum of nodes : "<< sum(root)<<endl; 
    return 0;
}
