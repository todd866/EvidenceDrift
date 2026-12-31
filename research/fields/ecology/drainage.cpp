// Route a gridded landscape to open edges. Input and output are native
// double rasters on stdin/stdout. Output is catchment area including self.
#include <algorithm>
#include <cmath>
#include <functional>
#include <iostream>
#include <string>
#include <queue>
#include <tuple>
#include <vector>

int main(int argc, char **argv) {
    int nr, nc;
    if (!std::cin.read(reinterpret_cast<char*>(&nr),sizeof nr) ||
        !std::cin.read(reinterpret_cast<char*>(&nc),sizeof nc) ||
        nr<1 || nc<1 || 1LL*nr*nc>10000000) return 1;
    int n=nr*nc;
    std::vector<double> z(n), area(n), filled(n);
    for(auto *v : {&z,&area})
        if(!std::cin.read(reinterpret_cast<char*>(v->data()),n*sizeof(double))) return 2;
    std::vector<int> parent(n,-1), order;
    using Node=std::tuple<double,int,int>;
    std::priority_queue<Node,std::vector<Node>,std::greater<Node>> q;
    for(int i=0;i<n;++i) {
        if(!std::isfinite(z[i]) || !(area[i]>0)) return 3;
        if(i<nc || i>=n-nc || i%nc==0 || i%nc==nc-1) {
            q.emplace(z[i],0,i);
            parent[i]=i;
            filled[i]=z[i];
        }
    }
    auto neighbours=[&](int i,auto visit) {
        for(int y=-1;y<=1;++y) for(int x=-1;x<=1;++x) {
            int r=i/nc+y,c=i%nc+x;
            if((x||y) && r>=0 && r<nr && c>=0 && c<nc)
                visit(r*nc+c,x,y);
        }
    };
    // Lowest spill level first. On flats retain first-discovery paths.
    while(!q.empty()) {
        auto [h,depth,i]=q.top(); q.pop();
        order.push_back(i);
        neighbours(i,[&](int j,int,int) {
            if(parent[j]!=-1) return;
            filled[j]=std::max(h,z[j]);
            parent[j]=i;
            q.emplace(filled[j],z[j]>h ? 0 : depth+1,j);
        });
    }
    for(auto it=order.rbegin();it!=order.rend();++it) {
        int i=*it;
        if(parent[i]==i) continue;
        double best=0;
        // A strictly lower neighbour always precedes i in the flood order.
        neighbours(i,[&](int j,int x,int y) {
            double slope=(filled[i]-filled[j])/std::hypot(0.8191520442889918*x,y);
            if(slope>best) { best=slope;parent[i]=j; }
        });
        area[parent[i]]+=area[i];
    }
    std::cout.write(reinterpret_cast<char*>(area.data()),n*sizeof(double));
    if(argc==2 && std::string(argv[1])=="--parents")
        std::cout.write(reinterpret_cast<char*>(parent.data()),n*sizeof(int));
    return std::cout ? 0 : 4;
}
