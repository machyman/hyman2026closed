// Platform: ChatGPT
// Vendor: OpenAI
// Model: GPT-6 (exact deployment ID unavailable)
// Mode: Codex Work Mode
// Independent integer boundary check. C++17. No RNG. Use with FINAL_code_1.py.
// g++ -O3 -std=c++17 -fopenmp *FINAL_code_2.cpp -o recount
// OMP_NUM_THREADS=4 ./recount > recount.txt
#include <cstdint>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;
using i64 = int64_t;
i64 count_primes(i64 n) {
    if(n<2) return 0;
    int r=1;
    while(i64(r+1)*(r+1)<=n) ++r;
    // Counts of surviving odd integers >=3. v<=r, or v=floor(n/i), odd i<=r.
    vector<int> small(r+1);
    vector<i64> large(r/2+1);
    for(int v=1; v<=r; ++v) small[v]=(v-1)/2;
    for(int i=1;i<=r;i+=2) large[i/2]=(n/i-1)/2;
    for(int p=3;p<=r;p+=2) {
        if(small[p]==small[p-1]) continue;
        int prev=small[p-1];
        i64 square=i64(p)*p;
        int end=int(min<i64>(r,n/square)), i=1;
        // In descending order of v, delete multiples p*j with j>=p surviving.
        for(;i<=end && i<=r/p;i+=2)
            large[i/2]-=large[(i*p)/2]-prev;
        const i64 np=n/p;
        for(;i<=end;i+=2)
            large[i/2]-=small[np/i]-prev;
        if(square<=r) {
            int v=r;
            for(int j=r/p;j>=p;--j) {
                int t=small[j]-prev;
                for(int b=j*p;v>=b;--v) small[v]-=t;
            }
        }
    }
    return large[0]+1; // prime 2
}
// Check strict/non-strict corner cases against an ordinary sieve.
void controls(){
    constexpr int bound=1000000;
    vector<bool> prime(bound+1,true);
    prime[0]=prime[1]=false;
    for(int p=2;p*p<=bound;++p) if(prime[p])
        for(int v=p*p;v<=bound;v+=p) prime[v]=false;
    int pi=0,tests=0,r=1;
    for(int n=1;n<=bound;++n){
        pi+=prime[n];
        if(n>r*r+1) ++r;
        if(n<=4096 || n>=r*r-1 || n%997==0){
            if(count_primes(n)!=pi) std::abort();
            ++tests;
        }
    }
    fprintf(stderr,"small and square-boundary tests: %d PASS\n",tests);
}
int main(){
    controls();
    vector<i64> x;
    for(i64 h=1;h<100000000000000LL;h*=10)
        for(int m=1;m<=9;++m) x.push_back(m*h);
    x.push_back(100000000000000LL);
    vector<i64> y(x.size());
    #pragma omp parallel for schedule(dynamic)
    for(int j=int(x.size())-1;j>=0;--j) y[j]=count_primes(x[j]);
    for(size_t j=0;j<x.size();++j)
        printf("%lld %lld\n",(long long)x[j],(long long)y[j]);
}
