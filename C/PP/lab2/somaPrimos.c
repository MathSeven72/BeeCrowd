/*
 * Arquivo: somaPrimos.c
 * Compilação: gcc -std=c99 somaPrimos.c -o somaPrimos
 * Autor: Matheus Souza 12021EEL021
 */

#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdbool.h>

bool e_primo (int x){
  if (x < 2) return false;

  for(int i=2; i<= sqrt(x); i++) {
    if ((x%i) == 0) return false;
  }
  return true;
}

int somaPrimos(int num, int numN) {
    int soma, i;
    soma = 0;
    for (i = num; i <= numN; i++) {
        if (e_primo(i)) {
            soma += i;
        } 
        else {
            continue;;
        }
    }
    return soma;
}
int main(void) {
    #if defined(_WIN32) || defined(_WIN64)
        system("chcp 65001"); // troca para UTF-8
    #endif
    
    int num, numN;

    printf("Digite dois números para saber a soma dos primos entre eles: ");
    scanf("%d %d", &num, &numN);

    printf("A soma de todos os primos neste intervalo é -> %d", somaPrimos(num, numN));

    
    return EXIT_SUCCESS;
}
