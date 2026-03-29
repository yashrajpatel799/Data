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
    
    void isCycleDfs(int src , int par, vector<bool> &vis){
        vis[sec] = true; 
        list<int> nieghbors =l[sec];

        for(int v :nieghbors) {
            if(!vis[v]) {
               if(isCycleDfs(v, scr, vis)) {
                  return true;
               }
            } else if(v != par){
                return true;
            }
            return false;
        }
    }
    bool iscycle(){
        vector<bool> &vis(V , false);

        for(int i=0; i<V; i++) {
            if(!vis[i]) {
                if(isCycleDfs(i, -1,vis)){
                    return true;
                }

            }
        }
    }
    
};
int main(){
    graph g(5);
    g.add_edge(0,1);
     g.add_edge(0,3);

    g.add_edge(1,2);
    g.add_edge(3,4); 

    cout<< g.iscycle()  << endl;
    return 0;
}




#include<iostream>
#include<vector>
#include<list>
using namespace std;

class graph {
    int V;
    list<int> *l;
public:
    graph(int V) {
        this->V = V;
        l = new list<int>[V];
    }

    void add_edge(int u, int v) {
        l[u].push_back(v);
        l[v].push_back(u);
    }


    bool isCycleDfs(int src, int par, vector<bool> &vis) {
        vis[src] = true;

        for (int v : l[src]) {
            if (!vis[v])   {
                if (isCycleDfs(v, src, vis)) {
                    return true;
                }
            } else if (v != par) {
                return true;
            }
        }
        return false;

    bool iscycle() {
        vector<bool> vis(V, false);

        for (int i = 0; i < V; i++) {
            if (!vis[i]) {
                if (isCycleDfs(i, -1, vis)) {
                    return true;
                }
            }
        }
        return false;
    }
};

int main() {
    graph g(5);
    g.add_edge(0, 1);
    g.add_edge(0, 3);
    g.add_edge(1, 2);
    g.add_edge(3, 4);

    cout << g.iscycle() << endl;  // Output: 0 (no cycle)
    return 0;
}
