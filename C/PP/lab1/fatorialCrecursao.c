/*
 * Arquivo: fatorialCrecursao.c
 * Compilação: gcc -std=c99 fatorialCrecursao.c -o fatorialCrecursao
 * Autor: Matheus Souza 12021EEL021
 */

#include <stdio.h>
#include <stdlib.h>

/*protótipo da função fatorial*/
double fatorial(int n);

int main(void) {
    #if defined(_WIN32) || defined(_WIN64)
        system("chcp 65001"); // troca para UTF-8
    #endif


    int numero;
    double f;
    
    printf("Digite o numero que deseja calcular o fatorial: ");
    scanf("%d",&numero);
    
    //chamada da função fatorial
    f = fatorial(numero);
    
    printf("Fatorial de %d! = %.0lf",numero,f);
    
    return EXIT_SUCCESS;
    }
//Função recursiva que calcula o fatorial
//de um numero inteiro n
double fatorial(int n){
    double vfat;
    
    if ( n <= 1 ){
        //Caso base: fatorial de n <= 1 retorna 1
        return (1);
    }
    else{
        //Chamada recursiva
        vfat = n * fatorial(n - 1);
        return (vfat);
    }
}

