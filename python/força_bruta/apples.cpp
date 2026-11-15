#include <bits/stdc++.h>
using namespace std;

string converte_binario(int n, int tamanho){
    string saida = "";
    while(n > 0){
        if(n & 1){
            saida = '1' + saida;
        }
        else{
            saida = '0' + saida;
        }

        n = n >> 1;
    }

    while(saida.size() < tamanho){
        saida = '0' + saida;
    }

    return saida;
}

int main(){
    int n;
    cin >> n;

    long long soma_total = 0;
    vector<long long> macas(n);

    for(int i = 0; i < n; i++){
        cin >> macas[i];
        soma_total += macas[i];
    }
    long long menor = soma_total;
    string valor_atual = "";
    for(int i = 0; i < (1 << n); i++){
        long long grupo1 = 0;
        long long grupo2 = 0;
        valor_atual = converte_binario(i, n);

        for(int j = 0; j < valor_atual.size(); j++){
            if(valor_atual[j] == '1'){
                grupo1 += macas[j];
            }
        }

        grupo2 = soma_total - grupo1;

        menor = min(menor, abs(grupo1 - grupo2));
    }

    cout << menor << endl;
}