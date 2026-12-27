// PMD 4.20(ii), unsigned arithmetic wraps modulo 2^64.
#include <cuda_runtime.h>
#include <vector>
#include <iostream>
#include <cstdlib>
using U=unsigned long long;
struct Ring {
 U m,j,r,r2;
 __device__ Ring(U p) {
   m=p*p*p; j=1;
   for(int i=0;i<6;i++)j*=2-m*j;
   j=0-j; r=(0-m)%m; r2=r;
   for(int i=0;i<64;i++)r2=add(r2,r2);
 }
 __device__ U add(U a,U b) const {U t=a+b;return t>=m?t-m:t;}
 __device__ U mul(U a,U b) const {
   U low=a*b, q=low*j, c=__umul64hi(a,b)+__umul64hi(q,m)+(low!=0);
   return c>=m?c-m:c;
 }
 __device__ U lift(U u) const {return mul(u%m,r2);}
 __device__ U inv(U a) const {
   long long x=0,y=1; U b=m;
   a%=m;
   while(a){U q=b/a,t=b%a;b=a;a=t;long long w=x-(long long)q*y;x=y;y=w;}
   return lift(x<0?m+x:x);
 }
};
__global__ void run(U* ps, U* out,int count){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=count)return;
 U p=ps[i];Ring g(p);
 U a=g.r,b=a,c=a,d=a,w=a,v=0,ans[4]={a,a,a,a};
 U x=g.inv(1728),y=g.inv(287496),z=g.inv(648),t=g.inv(54);
 for(U n=0;n+1<p;n++){
   U q=g.inv(n+1),i2=g.mul(q,q),i3=g.mul(i2,q);
   U ratio=g.mul(g.lift(24*(6*n+1)*(2*n+1)*(6*n+5)),i3);
   a=g.mul(g.mul(a,ratio),x); b=g.mul(g.mul(b,ratio),y);
   c=g.mul(g.mul(c,z),g.mul(i3,g.lift(8*(4*n+1)*(2*n+1)*(4*n+3))));
   d=g.mul(g.mul(d,t),g.mul(q,g.lift(4*n+2)));
   U tmp=g.add(g.mul(g.lift(9*n*n+9*n+3),w),g.mul(g.lift(27*n*n),v));
   v=w;w=g.mul(tmp==0?0:g.m-tmp,i2);
   ans[0]=g.add(ans[0],a);ans[1]=g.add(ans[1],b);ans[2]=g.add(ans[2],c);ans[3]=g.add(ans[3],g.mul(d,w));
 }
 for(int j=0;j<4;j++)out[4*i+j]=g.mul(ans[j],1);
}
void ok(cudaError_t e){if(e!=cudaSuccess){std::cerr<<cudaGetErrorString(e);std::exit(2);}}
int main(){
 std::vector<U> ps;U p;while(std::cin>>p){if(p<7||p>60000||p%4!=3||p==11)return 1;ps.push_back(p);}
 if(ps.empty())return 1;
 U *a,*b;auto bytes=ps.size()*sizeof(U);std::vector<U> rows(4*ps.size());
 ok(cudaMalloc(&a,bytes));ok(cudaMalloc(&b,bytes*4));ok(cudaMemcpy(a,ps.data(),bytes,cudaMemcpyHostToDevice));
 run<<<(ps.size()+63)/64,64>>>(a,b,(int)ps.size());ok(cudaGetLastError());ok(cudaDeviceSynchronize());
 ok(cudaMemcpy(rows.data(),b,bytes*4,cudaMemcpyDeviceToHost));ok(cudaFree(a));ok(cudaFree(b));
 for(int i=0;i<(int)rows.size();i++)std::cout<<rows[i]<<(i%4==3?'\n':' ');
}
