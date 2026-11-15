#include <bits/stdc++.h>
using namespace std;
void hanoi(int n, int inicio, int auxiliar, int fim){
    if(n==0){
        return;
    }
    else{
        //Move n-1 discos de inicio para auxiliar
        hanoi(n-1, inicio, fim,auxiliar);
        //depois que os discos menores saíram do caminho, restou apenas o maior disco no pino de origem 
        cout<<inicio<<" "<<fim<<endl;
        //Move os n-1 discos de auxiliar para fim
        hanoi(n-1, auxiliar, inicio, fim);
}
}
int main(){
    int n;
    cin>>n;
    cout<<pow(2,n)-1<<endl;
    hanoi(n,1,2,3);
}