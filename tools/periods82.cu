// Five factorial ratios. One thread per prime and base. Inputs 5 <= p <= 50000.
// Every product is exact in Montgomery form with odd modulus p^3 < 2^47.
#include <cuda_runtime.h>
#include <cstdio>
#include <cstdlib>
#include <vector>
using U=unsigned long long;
#define CHECK(cmd) do { auto e=(cmd); if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);} } while(0)
struct Ring {
    U m,n,r2;
    __device__ Ring(U m0):m(m0),n(1),r2(1) {
        for(int i=0;i<6;++i)n*=2-m*n;
        n=-n;
        for(int i=0;i<128;++i) r2=add(r2,r2);
    }
    __device__ U add(U a,U b) const { U s=a+b;return s>=m?s-m:s; }
    __device__ U mul(U a,U b) const {
        U t=a*b;
        U q=__umul64hi(a,b)+__umul64hi(t*n,m)+(t!=0);
        return q>=m?q-m:q;
    }
    __device__ U in(U a) const {return mul(a,r2);}
    __device__ U inv(U a) const {
        long long x=1,y=0;
        U b=m;
        while(a){ U q=b/a; U r=b-q*a;b=a;a=r;
            long long z=y-(long long)q*x;y=x;x=z;
        }
        return in(y<0?m+y:y);
    }
};
__global__ void periods(const int* ps,U* out,int N){
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=5*N)return;
    const int base[5]={1,4096,81,216,2304};
    const int sig[5]={2,2,4,3,4};
    int t=i/N,d=sig[t];
    U p=ps[i%N];Ring R(p*p*p);
    U B=R.inv(base[t]%R.m),s=R.in(1),v=R.m-s;
    U S=0,K=0,T=0,H=0,C=0,D=0,V=0;
    for(U k=0;k<p;k++){
        U y=R.in(k),a=R.mul(y,s),b=R.mul(y,a);
        S=R.add(S,s); K=R.add(K,a); T=R.add(T,b); H=R.add(H,R.mul(y,b)); V=R.add(V,v);
        if(k==p-1)break;
        U g=R.inv(k+1),c=R.mul(s,g),f=R.mul(c,g);
        C=R.add(C,c); D=R.add(D,f);
        // Cancel the next 2k+1 symbolically before reduction, even when 2k+1=p.
        U factor=d==2?8*(2*k+1)*(2*k+1):
                 d==3?6*(3*k+1)*(3*k+2):8*(4*k+1)*(4*k+3);
        v=R.mul(R.mul(R.mul(f,g),B),R.in(factor%R.m));
        s=R.mul(v,R.in(2*k+1));
    }
    // C and D use the endpoint s_(p-1)/p^3 = -1 (mod p). D only needs p^2.
    U data[7]={S,K,T,H,R.add(C,R.in(R.m-p*p)),R.add(D,R.in(R.m-p)),V};
    for(int j=0;j<7;j++)out[i*7+j]=R.mul(data[j],1)%(j==5?p*p:R.m);
}
int main(){
    std::vector<int> ps; int x;
    while(scanf("%d",&x)==1){if(x<5||x>50000)return 2;ps.push_back(x);}
    int N=int(ps.size());if(!N)return 2;
    int *dps; U *dy; std::vector<U> y(35*N);
    CHECK(cudaMalloc(&dps,N*sizeof(int)));CHECK(cudaMalloc(&dy,y.size()*sizeof(U)));
    CHECK(cudaMemcpy(dps,ps.data(),N*sizeof(int),cudaMemcpyHostToDevice));
    cudaEvent_t a,b; CHECK(cudaEventCreate(&a)); CHECK(cudaEventCreate(&b)); CHECK(cudaEventRecord(a));
    periods<<<(5*N+63)/64,64>>>(dps,dy,N);
    CHECK(cudaGetLastError());CHECK(cudaEventRecord(b));CHECK(cudaEventSynchronize(b));
    float ms; CHECK(cudaEventElapsedTime(&ms,a,b));printf("%.5f\n",ms);
    CHECK(cudaMemcpy(y.data(),dy,y.size()*sizeof(U),cudaMemcpyDeviceToHost));
    for(int i=0;i<N;i++)for(int j=0;j<35;j++)
        printf("%llu%c",y[(j/7*N+i)*7+j%7],j==34?'\n':' ');
    CHECK(cudaFree(dps)); CHECK(cudaFree(dy));
}
