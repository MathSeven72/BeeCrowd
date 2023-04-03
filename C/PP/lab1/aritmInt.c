/*
 * Arquivo: aritmInt.c
 * Compilação: gcc -std=c99 aritmInt.c -o aritmInt -lm
 * Autor: Matheus Souza Da Costa 12021EEL021
 */

#include <stdio.h>
#include <stdlib.h>
#include <math.h>

#ifndef M_PI
    #define M_PI (3.141592653589793115997963468544185161590576171875)
#endif


int main(void) {
    #if defined(_WIN32) || defined(_WIN64)
        system("chcp 65001"); // troca para UTF-8
    #endif

    int primeiroInt, segundoInt, sm, sub, mult, divi, modu;
    printf("coloque os numeros em uma unica linha!\n");
    scanf("%d %d", &primeiroInt, &segundoInt);
    sm = primeiroInt+segundoInt;
    sub = primeiroInt-segundoInt; 
    mult = primeiroInt*segundoInt; 
    divi = primeiroInt/segundoInt; 
    modu = primeiroInt%segundoInt; 
    printf("%d+%d = %d", primeiroInt, segundoInt, sm);
    printf(", %d-%d = %d", primeiroInt, segundoInt, sub);
    printf(", %d*%d = %d", primeiroInt, segundoInt, mult);
    printf(", %d/%d = %d", primeiroInt, segundoInt, divi);
    printf(", %d%%%d = %d", primeiroInt, segundoInt, modu);
    return EXIT_SUCCESS;
} 