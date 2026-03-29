#include<iostream>
#include<vector>
#include<list>
#include<queue>
using namespace std;

class graph{
     int V;
     list<int> *l;
public:
    graph(int V){
        this->V=V;
        l= new list<int>[V];
    }  
    
    
    void add_edge(int u,int v){
        l[u].push_back(v);
        l[v].push_back(u);
    }
     
    void print_edge(){
        for ( int i=0;i<V; i++){
            cout<< i <<": ";
            for(int nighbour :l[i]){
                cout<< nighbour<<" ";
            }
            cout<<endl;
        }
    }
    void bsf(){
        queue<int> Q;
        vector<bool> vis(V,false);
        Q.push(0);
        vis[0]=true;
        while(Q.size()>0){
             int u=Q.front();
            Q.pop();
            cout<< u<<" ";
            for(int v :l[u]){
                if(!vis[v]){
                    vis[v]=true;
                    Q.push(v);
                }
            }
        }
    }
    void dfshelper(int u,vector<int> &vis){
            cout<< u << " ";
            vis[u]=true;
            for(int v:l[u]){
                if(!vis[v]){
                    dfshelper(v,vis);
                }
            }
     }
     void dfs(){
        int src = 0;
        vector<int> vis(V, false);
        // this is for unconnected node 
        //    for(int i=0 ; i<V ; i++ ){
        //       if(!vis[i]){
        //         dfshelper(i,vis);
        //       }
        // //    }
        //    cout << endl;
           dfshelper(src,vis);
     }

    
};

int main(){
    graph g(5);
    g.add_edge(0,1);
    g.add_edge(1,2);
    g.add_edge(1,3);
    // g.add_edge(2,3);
    g.add_edge(2,4);
    cout<< "edge_ print : (node : nighbour)"<< endl;
    g.print_edge();
    cout<< "bfs"<< " : ";
    g.bsf();
    cout<<endl;
    cout<< "dfs : " ;
    g.dfs();

    return 0;
}