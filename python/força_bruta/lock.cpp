#include <bits/stdc++.h>
using namespace std;
string converte_binario(int n, int tamanho){
    string saida ="";
    while(n>0){
        if(n&1){
            saida='1'+saida;
        }
        else{
            saida='0'+saida;
        }
        n=n>>1;
    }
    while(saida.size()<tamanho){
        saida='0'+saida;
    }
    return saida;
}

int main(){
    int n;cin>>n;
    vector<int>angulos(n);
    long long valor_maximo=0;
    for(int i=0;i<n;i++){
        cin>>angulos[i];
        valor_maximo+=angulos[i];
    }
    for (int i=0;i<(1<<n);i++){
        long long valor_atual=0;
        string binario=converte_binario(i,n);
        for(int j=0;j<binario.size();j++){
            if(binario[j]=='1'){
                valor_atual+=angulos[j];
            }
            else{
                valor_atual-=angulos[j];
            } 
        }
        if(valor_atual==0 or valor_atual %360==0){
            cout<<"YES"<<endl;
            return 0;
        }
        
}
    cout<<"NO"<<endl;
        return 0;
}