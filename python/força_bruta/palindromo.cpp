#include <bits/stdc++.h>
using namespace std;
int main(){
    string n;
    cin>>n;
    int caracteres[26]={0};
    for(int i=0;i<n.size();i++){
        caracteres[n[i]-'a']+=1;
    }
    int maior = 0;
    int indice_maior;
    for (int i=25;i>=0;i--){
        if(caracteres[i]!=0){
            maior = caracteres[i];
            indice_maior = i;
            break;
        }
    }
    string saida(maior, char(indice_maior + 'a'));
    cout<<saida<<endl;
}