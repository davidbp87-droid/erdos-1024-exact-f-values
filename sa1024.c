#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int n,t;
static unsigned long long rngstate;
static unsigned long long rnd(void){rngstate^=rngstate<<13;rngstate^=rngstate>>7;rngstate^=rngstate<<17;return rngstate;}
int main(int argc,char**argv){
  n=atoi(argv[1]);t=atoi(argv[2]);
  long iters=atol(argv[3]);rngstate=strtoull(argv[4],0,10);
  double T0=argc>5?atof(argv[5]):1.0;
  // triples
  int triples[5000][3]; int nt=0;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++){
    triples[nt][0]=i;triples[nt][1]=j;triples[nt][2]=k;nt++;}
  // (t+1)-subsets
  int S=t+1;
  int *submask=malloc(sizeof(int)*200000); int ns=0;
  int idx[16]; for(int i=0;i<S;i++)idx[i]=i;
  while(1){
    int m=0; for(int i=0;i<S;i++)m|=1<<idx[i];
    submask[ns++]=m;
    int i; for(i=S-1;i>=0;i--){if(idx[i]<n-S+i){idx[i]++;for(int j=i+1;j<S;j++)idx[j]=idx[j-1]+1;break;}}
    if(i<0)break;
  }
  // for each triple, list of subset indices containing it
  int **tlist=malloc(sizeof(int*)*nt); int *tlen=calloc(nt,sizeof(int));
  for(int e=0;e<nt;e++){
    int em=(1<<triples[e][0])|(1<<triples[e][1])|(1<<triples[e][2]);
    tlist[e]=malloc(sizeof(int)*ns);
    for(int s=0;s<ns;s++) if((submask[s]&em)==em) tlist[e][tlen[e]++]=s;
  }
  unsigned char *inE=calloc(nt,1);
  int pairused[64][64]={0};
  int *cnt=calloc(ns,sizeof(int));
  int bad=ns, nedges=0;
  // greedy random maximal packing init
  for(int rep=0;rep<nt*3;rep++){
    int e=rnd()%nt;
    if(inE[e])continue;
    int a=triples[e][0],b=triples[e][1],c=triples[e][2];
    if(pairused[a][b]||pairused[a][c]||pairused[b][c])continue;
    inE[e]=1;nedges++;pairused[a][b]=pairused[a][c]=pairused[b][c]=1;
    for(int i=0;i<tlen[e];i++){int s=tlist[e][i]; if(cnt[s]==0)bad--; cnt[s]++;}
  }
  int best=bad; unsigned char *bestE=malloc(nt); memcpy(bestE,inE,nt);
  printf("init bad=%d edges=%d ns=%d\n",bad,nedges,ns);fflush(stdout);
  for(long it=0;it<iters;it++){
    double frac=(double)it/iters;
    double temp=T0*(1-frac)+0.005;
    int e=rnd()%nt;
    int a=triples[e][0],b=triples[e][1],c=triples[e][2];
    if(!inE[e]&&(pairused[a][b]||pairused[a][c]||pairused[b][c]))continue;
    int delta=inE[e]?-1:1;
    int dbad=0;
    for(int i=0;i<tlen[e];i++){int s=tlist[e][i];
      if(delta==1&&cnt[s]==0)dbad--;
      if(delta==-1&&cnt[s]==1)dbad++;}
    // score: bad - 0.02*edges ; accept by score change
    double dscore=dbad-0.02*delta;
    if(dscore<=0||(rnd()%1000000)/1e6<exp(-dscore/temp)){
      inE[e]=!inE[e];nedges+=delta;bad+=dbad;
      pairused[a][b]=pairused[a][c]=pairused[b][c]=(delta==1);
      for(int i=0;i<tlen[e];i++)cnt[tlist[e][i]]+=delta;
      if(bad<best){best=bad;memcpy(bestE,inE,nt);
        printf("it=%ld best bad=%d edges=%d\n",it,best,nedges);fflush(stdout);
        if(best==0)break;}
    }
  }
  printf("BEST bad=%d\n",best);
  int be=0; for(int e=0;e<nt;e++)if(bestE[e])be++;
  printf("edges %d\n",be);
  for(int e=0;e<nt;e++)if(bestE[e])printf("%d %d %d\n",triples[e][0],triples[e][1],triples[e][2]);
  return 0;
}
