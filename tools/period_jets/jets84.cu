// Four Lucas outputs per row and three factorial moments per rational point.
// Run only via jets84.py, with primes 5..50000. Montgomery modulus < 2^47.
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

constexpr int ROWS=14+19, WIDTH=14*4+19*3;
__global__ void periods(const int* ps,U* out,int N){
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=ROWS*N)return;
    int j=i/N; U p=ps[i%N],m=p*p*p; Ring R(m);
    U* row=out+WIDTH*(i%N);
    const long long bs[ROWS]={27,108,64,-64,64,-8,-64,-64,64,-64,64,-64,-4096,-1,
    -192,-1024,-12288,20736,-82944,-27,8,216,3375,2304,648,-3969,-3375,
    -884736LL,-884736000LL,-147197952000LL,-262537412640768000LL,1,4096};
    const int ds[ROWS]={1,1,2,2,2,2,2,2,2,2,2,2,2,2,3,4,4,4,4,3,3,3,3,4,4,4,6,6,6,6,6,2,2};
    const int A[14]={1,4,1,1,1,2,2,2,3,5,12,10,5,16};
    const int B[14]={-1,2,-1,-1,-1,-1,-1,-1,-1,-1,-1,1,8,1};
    const int jump[14]={1,1,6,12,24,3,4,12,6,12,6,4,4,3};
    int d=ds[j];U one=R.in(1),two=R.in(2),u=0,v=two,a=0,b=0,delta=one;
    if(j<14){
        U r=R.in(A[j]),q=R.in((m+B[j])%m),f=0,g=one,h=two,l=r;
        for(int n=0;n<jump[j];++n){
            U x=R.add(R.mul(r,g),m-R.mul(q,f)),y=R.add(R.mul(r,l),m-R.mul(q,h));
            f=g;g=x;h=l;l=y;delta=R.mul(delta,q);
        }
        a=f;b=h;
    }
    long long base=bs[j]%(long long)m;
    U den=base<0?m+base:base,s=one,S=0,K=0,T=0,H=0,trace=b;
    if(den%p){
        U inv=R.inv(den);
        for(U k=0;k<p;++k){
            U y=R.in(k);
            if(j<14){
                U su=R.mul(s,u),sv=R.mul(s,v);
                S=R.add(S,su);K=R.add(K,sv);T=R.add(T,R.mul(su,y));H=R.add(H,R.mul(sv,y));
                U x=R.add(R.mul(trace,a),m-R.mul(delta,u)),z=R.add(R.mul(trace,b),m-R.mul(delta,v));
                u=a;v=b;a=x;b=z;
            }else{
                U sk=R.mul(s,y);
                S=R.add(S,s);K=R.add(K,sk);T=R.add(T,R.mul(sk,y));
            }
            if(k+1==p)break;
            U g=R.inv(k+1),e=R.mul(R.mul(s,g),g);
            U f=d==1?3*(3*k+1)*(3*k+2):d==2?8*(2*k+1)*(2*k+1):
                d==3?6*(3*k+1)*(3*k+2):d==4?8*(4*k+1)*(4*k+3):24*(6*k+1)*(6*k+5);
            if(d!=1)e=R.mul(R.mul(e,g),R.in(2*k+1));
            s=R.mul(R.mul(e,inv),R.in(f%m));
        }
    }
    row+=(j<14?4*j:56+3*(j-14));
    row[0]=R.mul(S,1);row[1]=R.mul(K,1);row[2]=R.mul(T,1);
    if(j<14)row[3]=R.mul(H,1);
}
int main(){
    std::vector<int> ps; int x;
    while(scanf("%d",&x)==1){if(x<5||x>50000)return 2;ps.push_back(x);}
    int N=int(ps.size());if(!N)return 2;
    int *dps; U *dy; std::vector<U> y(WIDTH*N);
    CHECK(cudaMalloc(&dps,N*sizeof(int)));CHECK(cudaMalloc(&dy,y.size()*sizeof(U)));
    CHECK(cudaMemcpy(dps,ps.data(),N*sizeof(int),cudaMemcpyHostToDevice));
    cudaEvent_t a,b; CHECK(cudaEventCreate(&a)); CHECK(cudaEventCreate(&b)); CHECK(cudaEventRecord(a));
    periods<<<(ROWS*N+63)/64,64>>>(dps,dy,N);
    CHECK(cudaGetLastError());CHECK(cudaEventRecord(b));CHECK(cudaEventSynchronize(b));
    float ms; CHECK(cudaEventElapsedTime(&ms,a,b));printf("%.5f\n",ms);
    CHECK(cudaMemcpy(y.data(),dy,y.size()*sizeof(U),cudaMemcpyDeviceToHost));
    for(int i=0;i<N;i++)for(int j=0;j<WIDTH;j++)
        printf("%llu%c",y[i*WIDTH+j],j==WIDTH-1?'\n':' ');
    CHECK(cudaFree(dps)); CHECK(cudaFree(dy));
}
