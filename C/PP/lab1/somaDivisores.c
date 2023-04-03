/*
 * Arquivo: somaDivisores.c
 * Compilação: gcc -std=c99 somaDivisores.c -o somaDivisores
 * Autor: Matheus Souza 12021EEL021
 */

#include <stdio.h>
#include <stdlib.h>

int main(void) {
    #if defined(_WIN32) || defined(_WIN64)
        system("chcp 65001"); // troca para UTF-8
    #endif

    int n, contador, soma, resto;
    printf("Digite um numero em que deseja saber \na soma de todos os divisores inteiros: ");
    scanf("%d", &n);
    contador = 1;
    soma = 0;
    /*Para a resolução deste problema utilizei o mesmo
    conceito para o metodo de gauss com um pequeno adendo que é o verificador para saber o resto da divisão ele sendo == 0 então 
    ele soma esse divisor aos outros obtendo o resultado*/
    while (contador <= n){
        resto = n % contador;
        if (resto == 0){
            soma = soma + contador;
            ++contador;
        }
        else{
            ++contador;
            continue;
        }
    }
    
    printf("σ1(%d) = %d", n, soma);

    return EXIT_SUCCESS;
}
