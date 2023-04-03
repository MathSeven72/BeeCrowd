/*
 * Arquivo: divisores.c
 * Compilação: gcc -std=c99 divisores.c -o divisores
 * Autor: Igor Peretta
 */

#include <stdio.h>
#include <stdlib.h>

int main(void) {
    #if defined(_WIN32) || defined(_WIN64)
        system("chcp 65001"); // troca para UTF-8
    #endif

    int numero;
    printf("Informe um número inteiro positivo: ");
    scanf("%d", &numero);

    for(int i = 1; i <= numero; i++)
        if(numero % i == 0)
            printf("%d%s", i, 
                ((i==maior || i==maior-1)? 
                    "":
                    (i==maior-2 || i==maior-3)?
                        " e ":", "));

    return EXIT_SUCCESS;
}
