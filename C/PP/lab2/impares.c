/*
 * Arquivo: impares.c
 * Compilação: gcc -std=c99 impares.c -o impares
 * Autor: Matheus Souza 12021EEL021
 */

#include <stdio.h>
#include <stdlib.h>

int main(void) {
    #if defined(_WIN32) || defined(_WIN64)
        system("chcp 65001"); // troca para UTF-8
    #endif

    int menor, maior, aux;

    printf("informe dois numeros um menor e outro maior: ");
    scanf("%d %d", &menor, &maior);
    
    if (menor > maior) {
        aux = maior;
        maior = menor;
        menor = maior;
    }

    for (int i = menor; i <= maior; i++) {
        if (i%2){
            printf("%d%s", i, 
                ((i==maior || i==maior-1)? 
                    "":
                    (i==maior-2 || i==maior-3)?
                        " e ":", "));
        }
    }

    return EXIT_SUCCESS;
}
