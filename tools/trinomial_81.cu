// nvcc -O3 -std=c++17 -arch=sm_86 trinomial_81.cu -o trinomial_81
#include <cuda_runtime.h>
#include <iostream>
#include <vector>
#include <cstdlib>
using I = long long;
void check(cudaError_t e) {
    if(e!=cudaSuccess){std::cerr<<cudaGetErrorString(e)<<"\n";std::exit(2);}
}
__device__ I mod(I a,I m) { I r=a%m; return r<0?r+m:r; }
__device__ I inv(I a,I m) {
    I u=1,v=0,r=mod(a,m),s=m;
    while(s) {
        I q=r/s, t=r-q*s, w=u-q*v;
        r=s; s=t; u=v; v=w;
    }
    return mod(u,m);
}
__global__ void moments(const I *ps,I *out,int n,I b,I c,I d,I e,int col,I u,I v,I h,I l) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=n)return;
    I p=ps[i], m=p*p*(p<=1447?p:1);
    I x=inv(d,m),y=inv(e,m),t0=0,t1=1,a=1,r=1;
    I f=0,g=0,j=0,z=0,delta=b*b-4*c;
    for(I k=0;k<p;++k) {
        I t=t1*t1%m*t1%m, A=a*t%m,B=r*t%m;
        f=(f+A)%m; g=(g+B)%m;
        j=(j+A*(u*k+v))%m; z=(z+B*(h*k+l))%m;
        if(k+1<p){
            I w=mod((2*k+1)*b*t1-k*delta*t0,m);
            t0=t1; t1=w*inv(k+1,m)%m;
            a=a*x%m; r=r*y%m;
        }
    }
    out[9*i+col]=f; out[9*i+col+1]=g;
    if(col==0){out[9*i+4]=j; out[9*i+5]=z;}
    if(col==6)out[9*i+8]=j;
}
int main(){
    I p; std::vector<I> ps;
    while(std::cin>>p){if(p<7||p>50000)return 1;ps.push_back(p);}
    if(ps.empty()) return 1;
    int n=ps.size(), blocks=(n+63)/64;
    std::vector<I> data(n*9); I *in,*out;
    size_t len=sizeof(I)*n;
    check(cudaMalloc(&in,len)); check(cudaMalloc(&out,9*len));
    check(cudaMemcpy(in,ps.data(),len,cudaMemcpyHostToDevice));
    moments<<<blocks,64>>>(in,out,n,2,3,8,-64,0,3,2,3,1); check(cudaGetLastError());
    moments<<<blocks,64>>>(in,out,n,2,9,-64,512,2,0,0,0,0); check(cudaGetLastError());
    moments<<<blocks,64>>>(in,out,n,22,441,-512000,4096,6,126,31,0,0); check(cudaGetLastError());
    check(cudaDeviceSynchronize());
    check(cudaMemcpy(data.data(),out,9*len,cudaMemcpyDeviceToHost));
    check(cudaFree(in)); check(cudaFree(out));
    for(int i=0;i<n*9;++i)std::cout<<data[i]<<(i%9==8?'\n':' ');
}
