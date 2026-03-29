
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
    bool BFSdecter(int src,vector<bool> &vis){
        queue<pair<int,int>> q;
        q.push({src,-1});
        vis[src]= true;

        while(q.size()>0){
            int u = q.front().first;
            int parU =q.front().second;
            q.pop();
            list<int> nieghour=l[u];
            for(int v:nieghour){
                if(!vis[v]){
                    q.push({v,u});
                    vis[v] =true;


                } else if(v !=parU){
                    return true;
                }
            }
        }
        return false;
    } 
    bool iscycle(){
        vector<bool> vis(V,false);
        for(int i=0; i<V;i++){
            if(BFSdecter(i,vis)){
                return true;
            }
        }
    } 
};

int main(){
    graph g(5);

    g.add_edge(0,1);
    g.add_edge(0,2);
    g.add_edge(0,3);
    g.add_edge(1,5);
    g.add_edge(3,4);
    

    cout<< g.iscycle()<<endl;

return 0;
}
