// nvcc -O3 -std=c++17 -arch=sm_86 weight_two85.cu -o weight_two85
#include <cuda_runtime.h>
#include <vector>
#include <algorithm>
#include <iostream>
#include <cstdlib>
using I=unsigned long long;
void ok(cudaError_t e){
    if(e!=cudaSuccess){std::cerr<<cudaGetErrorString(e)<<"\n";std::exit(2);}
}
__global__ void harmonic(const I* ps,I* values) {
    int i=blockIdx.x, j=threadIdx.x;
    I p=ps[i], a=0,b=1;
    __shared__ I A[256],B[256];
    for(I t=j+1;t<=p/3;t+=256){
        I q=t*t%p;
        a=(a*q+b)%p;
        b=b*q%p;
    }
    A[j]=a;B[j]=b;
    __syncthreads();
    for(int d=128;d>0;d/=2) {
        if(j<d){
            A[j]=(A[j]*B[j+d]+B[j]*A[j+d])%p;
            B[j]=B[j]*B[j+d]%p;
        }
        __syncthreads();
    }
    if(!j){
        I q=9*A[0]%p,v=B[0];
        for(I k=p-2;k;k/=2){if(k&1)q=q*v%p;v=v*v%p;}
        values[i]=q;
    }
}
int main(){
    I p; std::vector<I> ps;
    while(std::cin>>p){if(p<5||p>10000000||p%6!=5)return 1;ps.push_back(p);}
    if(ps.empty())return 1;
    std::vector<I> values(ps.size());I *in,*out;
    auto bytes=ps.size()*sizeof(I);
    ok(cudaMalloc(&in,bytes));ok(cudaMalloc(&out,bytes));
    ok(cudaMemcpy(in,ps.data(),bytes,cudaMemcpyHostToDevice));
    for(int i=0;i<(int)ps.size();i+=512){
        int n=std::min(512,(int)ps.size()-i);
        harmonic<<<n,256>>>(in+i,out+i);ok(cudaGetLastError());ok(cudaDeviceSynchronize());
    }
    ok(cudaMemcpy(values.data(),out,bytes,cudaMemcpyDeviceToHost));
    ok(cudaFree(in));ok(cudaFree(out));
    for(I v:values)std::cout<<v<<"\n";
}
