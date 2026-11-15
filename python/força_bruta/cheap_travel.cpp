#include <bits/stdc++.h>
using namespace std;
int main(){
    int n, m, a ,b;
    cin>>n>>m>>a>>b;
    int ans=0;
    //Primeiro caso: comprar todos indiviuais e não ter que lidar com restos
    int custo_individual = n*a;
    //Segundo caso: comprar a maior quantidade possivel de coletivos e, se tiver restos, lidar com eles
    int custo_coletivo = b*(n/m);
    int viagens_restantes = n%m;
    if(viagens_restantes>0){
        custo_coletivo+= min(b, a*viagens_restantes);
    }
    ans = min(custo_individual,custo_coletivo);
    cout<<ans<<endl;
}