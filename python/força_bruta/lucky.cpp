#include <bits/stdc++.h>
using namespace std;
long long n, resposta = LLONG_MAX;
void gerar(string s, int quatro, int sete, int tamanho) {
    if (s.size() == tamanho) {
        if (quatro == sete) {
            long long x = stoll(s);

            if (x >= n && x < resposta) {
                resposta = x;
            }
        }
        return;
    }

    gerar(s + "4", quatro + 1, sete, tamanho);
    gerar(s + "7", quatro, sete + 1, tamanho);
}

int main() {
    cin >> n;

    for (int tamanho = 2; tamanho <= 12; tamanho += 2) {
        gerar("", 0, 0, tamanho);
    }

    cout << resposta << '\n';

    return 0;
}
