// Initial heights for the two-thirds cutoff. All factors reduced below p^2 < 2^32.
#include <cuda_runtime.h>
#include <cstdio>
#include <cstdlib>
#include <vector>
using U=unsigned long long;
#define CHECK(cmd) do { auto e=(cmd); if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);} } while(0)

__device__ U inv(U a,U m){
    long long u=1,v=0;
    U b=m;
    while(a){U q=b/a,r=b-q*a;b=a;a=r;
        long long t=v-(long long)q*u;v=u;u=t;}
    return v<0?m+v:v;
}
__global__ void heights(const int* ps,U* out,int N){
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=N)return;
    U p=ps[i],m=p*p,l=p/3,c=2*l+1;
    U w=1,y=0,b=1,t=0,d=1,g=1;
    if(p%3==2){U j=inv(c,p);t=j*j%p;}
    for(U k=1;k<=l;k++){
        U j=inv(k,m);
        w=w*(l+1-k)%m*inv(l+k,m)%m;
        y=(y+(1+w*w%m)*j%m*j)%m;
        if(p%3==2){
            b=b*(l+1-k)%p*(j%p)%p;
            d=d*(l+k)%p*(j%p)%p;
            U z=b*inv(c-k,p)%p;
            t=(t+z*z)%p;
        }
    }
    if(p%3==2){
        for(U k=1;k<=c;k++)g=g*(c+k)%m*inv(k,m)%m;
    }
    out[4*i]=y;out[4*i+1]=t;out[4*i+2]=d;out[4*i+3]=g;
}
int main(){
    std::vector<int> ps; int x;
    while(scanf("%d",&x)==1){if(x<5||x>50000)return 2;ps.push_back(x);}
    int N=int(ps.size());if(!N)return 2;
    int *dps; U *dy; std::vector<U> y(4*N);
    CHECK(cudaMalloc(&dps,N*sizeof(int)));CHECK(cudaMalloc(&dy,y.size()*sizeof(U)));
    CHECK(cudaMemcpy(dps,ps.data(),N*sizeof(int),cudaMemcpyHostToDevice));
    cudaEvent_t a,b; CHECK(cudaEventCreate(&a)); CHECK(cudaEventCreate(&b)); CHECK(cudaEventRecord(a));
    heights<<<(N+63)/64,64>>>(dps,dy,N);
    CHECK(cudaGetLastError());CHECK(cudaEventRecord(b));CHECK(cudaEventSynchronize(b));
    float ms; CHECK(cudaEventElapsedTime(&ms,a,b));printf("%.5f\n",ms);
    CHECK(cudaMemcpy(y.data(),dy,y.size()*sizeof(U),cudaMemcpyDeviceToHost));
    for(int i=0;i<N;i++)for(int j=0;j<4;j++)
        printf("%llu%c",y[4*i+j],j==3?'\n':' ');
    CHECK(cudaFree(dps)); CHECK(cudaFree(dy));
}
