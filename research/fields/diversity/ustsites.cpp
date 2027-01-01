// Per-distance sums for a single diploid genome. Chromosomes separated by gaps.
// Each nonzero site contributes to the left margin, joint product and right
// margin in two sweeps. Counts are cached once per marker layout.
extern "C" void moments(int n, const double* pos, const unsigned char* g,
                        int* left, int* right, int* joint) {
    for(int i=0;i<n;++i) {
        const int x=g[i];
        if(!x) continue;
        for(int j=i+1;j<n;++j) {
            double d=pos[j]-pos[i];
            if(d>=.1) break;
            int k=int(d/.00001);
            left[k]+=x;
            joint[k]+=x*g[j];
        }
        for(int j=i-1;j>=0;--j) {
            double d=pos[i]-pos[j];
            if(d>=.1) break;
            right[int(d/.00001)]+=x;
        }
    }
}
