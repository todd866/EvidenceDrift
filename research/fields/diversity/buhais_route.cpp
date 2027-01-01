// Shortest dry path on a regular Gulf grid. Input is a row-major uint8 dry mask.
#include <algorithm>
#include <cmath>
#include <iostream>
#include <limits>
#include <queue>
#include <vector>

int main(int argc, char **argv) {
    if (argc < 2 || argc > 3) return 1;
    const int r = std::stoi(argv[1]);
    if (r != 60 && r != 240) return 1;
    const int w = 9*r, h = 5*r, n = w*h;
    std::vector<char> dry(n);
    if (!std::cin.read(dry.data(), n)) return 1;
    int a = 4*r*w + 23*r/4, b = r*w + 6*r;
    if (argc==3 && std::string(argv[2])=="north") std::swap(a,b);
    if (!dry[a] || !dry[b]) return 1;
    const double rad = std::acos(-1.)/180, km = 6371*rad/r;
    std::vector<double> ew(h), diag(h), d(n, std::numeric_limits<double>::infinity());
    for (int i=0; i<h; ++i) {
        ew[i] = km*std::cos((29-(i+0.5)/r)*rad);
        diag[i] = km*std::hypot(1.,std::cos((29-(i+1.)/r)*rad));
    }
    using Item = std::pair<double,int>;
    std::priority_queue<Item,std::vector<Item>,std::greater<Item>> queue;
    std::vector<int> prev(n,-1);
    d[a]=0;
    queue.emplace(0,a);
    while (!queue.empty()) {
        auto [cost,u] = queue.top();
        queue.pop();
        if (cost>d[u]) continue;
        if (argc==2 && u==b) break;
        const int row=u/w, col=u%w;
        for (int i=-1; i<=1; ++i) for (int j=-1; j<=1; ++j) {
            if ((!i && !j) || row+i<0 || row+i>=h || col+j<0 || col+j>=w) continue;
            const int v = u+i*w+j;
            if (!dry[v] || !dry[u+i*w] || !dry[u+j]) continue;
            const double step = !i ? ew[row] : !j ? km : diag[std::min(row,row+i)];
            if (cost+step<d[v]) {
                d[v]=cost+step;
                prev[v]=u;
                queue.emplace(d[v],v);
            }
        }
    }
    if (argc==3) {
        std::cout.write(reinterpret_cast<const char*>(d.data()),n*sizeof(double));
        return 0;
    }
    if (!std::isfinite(d[b])) return 2;
    std::cout.precision(15);
    std::cout<<d[b]<<"\n";
    for (int u=b; u!=-1; u=prev[u]) std::cout<<u<<" ";
}
