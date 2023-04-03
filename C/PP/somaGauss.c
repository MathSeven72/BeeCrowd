/*
 * Arquivo: somaGauss.c
 * Compilação: gcc -std=c99 template.c -o template
 * Autor: Matheus Souza 12021EEL021
 */

#include <stdio.h>
#include <stdlib.h>


int main(void) {
    #if defined(_WIN32) || defined(_WIN64)
        system("chcp 65001"); // troca para UTF-8
    #endif

    int numero, soma, contador, check, i, gauss = 1, laco = 2;
    float cont1, soma1, num1, metade;
    
    
    printf("Digite um numero maior que 1: ");

    
    scanf("%d", &numero);
    
    printf("\nComo gostaria que fosse resolvido?\nMetodo de gauss ou a força bruta\n(obs. responda somente 1 para gauss ou 2 para Força bruta)\n");
    
    scanf("%d", &check);
    /*apartir daqui o programa irá identificar como será solucionado*/

    /*se for por laço será utilizado um laço 'while'*/
    if (laco == check){
        contador = 1;
        soma = 0;
        while(contador <= numero){
            soma = soma + contador;
            ++contador;
        }
        printf("Força bruta -> %d", soma);
    }
    /*agora se for solicitado o metodo de gauss será utilizado este*/
    if (gauss == check){
        metade = numero/2.0;
        cont1 = numero + 1.0;
        soma1 = metade*cont1;
        printf("Gauss -> %.0f", soma1);
    

    }


    return EXIT_SUCCESS;
}
