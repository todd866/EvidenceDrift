// One high-to-high cycle. Times in seconds relative to low water.
// half[i] is the half-width of the cell's usable interval, negative if absent.
#include <algorithm>
#include <functional>
#include <queue>
#include <utility>
#include <vector>
extern "C" void cycle(int rows, int cols, const double* half, double limit,
                      double step, int diagonal, double* arrival) {
    using Node=std::pair<double,int>;
    std::priority_queue<Node,std::vector<Node>,std::greater<Node>> q;
    for (int i=0;i<rows*cols;++i) {
        if (arrival[i]<=limit && half[i]>=limit) {
            q.emplace(-limit,i);
            arrival[i]=-limit;
        } else arrival[i]=limit+1;
    }
    while (!q.empty()) {
        auto [t,i]=q.top();
        q.pop();
        if (t>arrival[i]) continue;
        int r=i/cols,c=i%cols;
        for(int dr=-1;dr<=1;++dr) for(int dc=-1;dc<=1;++dc) {
            if ((!dr && !dc) || r+dr<0 || r+dr>=rows || c+dc<0 || c+dc>=cols) continue;
            int j=i+dr*cols+dc;
            if (arrival[j]<=t || half[j]<0) continue;
            double width=std::min(half[i],half[j]), dt=step;
            if (dr && dc) {
                if(!diagonal) continue;
                // Disallow corner-cutting across flooded cells.
                width=std::min({width,half[i+dr*cols],half[i+dc]});
                dt*=1.4142135623730951;
            }
            double candidate=std::max(t,-width)+dt;
            if (candidate<=width && candidate<arrival[j]) {
                arrival[j]=candidate;
                q.emplace(candidate,j);
            }
        }
    }
}
