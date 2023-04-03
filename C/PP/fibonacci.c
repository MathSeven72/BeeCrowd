/*
 * Arquivo: fibonacci.c
 * Compilação: gcc -std=c99 fibonacci.c -o fibonacci
 * Autor: Matheus Souza 12021EEL021
 */

#include <stdio.h>
#include <stdlib.h>

int main(void) {
    #if defined(_WIN32) || defined(_WIN64)
        system("chcp 65001"); // troca para UTF-8
    #endif
    
    int i, n, ante, atual, prox;

    printf("Digite quantos termos da série de fibonacci você deseja: ");
    scanf("%d", &n);

    ante = 0;
    atual = 1;
    
    printf("%d, %d, ", ante, atual);
    
    for (i=0; i<n-2; i++){
        prox = ante+atual;
        ante = atual;
        atual = prox;
        printf("%d, ", prox);
    }
    printf("...");
    
    

    return EXIT_SUCCESS;
}