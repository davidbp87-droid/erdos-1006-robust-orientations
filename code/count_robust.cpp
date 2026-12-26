// Exact count of robust (fully independent) acyclic orientations:
// acyclic orientations in which reversing any single edge creates no
// directed cycle (every edge independent; West's "fully orientable"
// orientations). Backtracking over edges with reachability pruning:
// an arc a->b is rejected if it closes a directed cycle, if an earlier
// directed a..b path makes it dependent, or if it completes an alternate
// directed path making an earlier arc dependent. These conditions are
// also sufficient at a leaf, so leaves are exactly the robust orientations.
#include <bits/stdc++.h>
using namespace std;
int n; vector<pair<int,int>> edges, arcs, firstWitness;
long long nodes=0,total=0;
void rec(int idx, vector<unsigned int>& reach){
 nodes++;
 if(idx==(int)edges.size()){ total++; if(firstWitness.empty()) firstWitness=arcs; return; }
 auto [u,v]=edges[idx];
 for(int dir=0;dir<2;dir++){
   int a=dir?v:u, b=dir?u:v;
   if((reach[b]>>a)&1u) continue;
   if((reach[a]>>b)&1u) continue;
   bool bad=false;
   for(auto [x,y]:arcs){
     bool xa=(x==a)||((reach[x]>>a)&1u);
     bool by=(y==b)||((reach[b]>>y)&1u);
     if(xa&&by){bad=true;break;}
   }
   if(bad) continue;
   vector<unsigned int> nr=reach;
   unsigned int add=reach[b]|(1u<<b);
   for(int x=0;x<n;x++) if(x==a||((reach[x]>>a)&1u)) nr[x]|=add;
   arcs.push_back({a,b}); rec(idx+1,nr); arcs.pop_back();
 }
}
int girth(){
 vector<vector<int>> adj(n);
 for(auto [u,v]:edges){adj[u].push_back(v);adj[v].push_back(u);}
 int best=1000000;
 for(int s=0;s<n;s++){
   vector<int> dist(n,-1),par(n,-1); queue<int> q; dist[s]=0;q.push(s);
   while(!q.empty()){int x=q.front();q.pop();
     for(int y:adj[x]){
       if(dist[y]==-1){dist[y]=dist[x]+1;par[y]=x;q.push(y);}
       else if(y!=par[x]&&x!=par[y]) best=min(best,dist[x]+dist[y]+1);
     }}
 }
 return best;
}
void run(string name,int nn,vector<pair<int,int>> e){
 n=nn; sort(e.begin(),e.end()); e.erase(unique(e.begin(),e.end()),e.end()); edges=e;
 nodes=0;total=0;arcs.clear();firstWitness.clear();
 vector<unsigned int> reach(n,0);
 auto t0=chrono::steady_clock::now(); rec(0,reach); auto t1=chrono::steady_clock::now();
 cout<<name<<","<<n<<","<<edges.size()<<","<<girth()<<","<<total<<","<<nodes<<","
     <<fixed<<setprecision(3)<<chrono::duration<double>(t1-t0).count()<<",\"";
 for(size_t i=0;i<firstWitness.size();i++){ if(i)cout<<" "; cout<<firstWitness[i].first<<"->"<<firstWitness[i].second; }
 cout<<"\"\n"<<flush;
}
vector<pair<int,int>> gp(int N,int k){
 vector<pair<int,int>> e;
 for(int i=0;i<N;i++){e.push_back({i,(i+1)%N});e.push_back({i,i+N});e.push_back({N+i,N+(i+k)%N});}
 for(auto &p:e) if(p.first>p.second) swap(p.first,p.second);
 return e;
}
int main(){
 cout<<"graph,vertices,edges,girth,robust_orientations,nodes,seconds,witness\n";
 for(int N=5;N<=12;N++){vector<pair<int,int>> e;
   for(int i=0;i<N;i++)e.push_back({min(i,(i+1)%N),max(i,(i+1)%N)});
   run("C"+to_string(N),N,e);}
 run("Petersen GP5-2",10,gp(5,2));
 run("GP7-2",14,gp(7,2));
 {vector<pair<int,int>> e;
  for(int i=0;i<14;i++)e.push_back({min(i,(i+1)%14),max(i,(i+1)%14)});
  for(int i=1;i<14;i+=2){int j=(i+5)%14;e.push_back({min(i,j),max(i,j)});}
  run("Heawood",14,e);}
 run("Mobius-Kantor GP8-3",16,gp(8,3));
 run("GP9-2",18,gp(9,2));
 run("Dodecahedron GP10-2",20,gp(10,2));
 run("Desargues GP10-3",20,gp(10,3));
 return 0;
}
