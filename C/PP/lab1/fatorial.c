/*
 * Arquivo: fatorial.c
 * Compilação: gcc --std=c99 fatorial.c -o fatorial
 * Autor: Matheus Souza 12021EEL021
 */

#include <stdio.h>
#include <stdlib.h>

int main(void) {
    #if defined(_WIN32) || defined(_WIN64)
        system("chcp 65001"); // troca para UTF-8
    #endif

    int numero;
    unsigned long long int fatorial = 1;
    printf("Entre com um número maior do que 1: ");
    scanf("%d", &numero);

    printf("%d! = ", numero);

    while(numero > 1) {
        fatorial *= numero;
        numero--;
    }

    printf("%llu\n", fatorial);

    return EXIT_SUCCESS;
}