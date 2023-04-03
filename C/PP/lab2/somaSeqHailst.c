/*
 * Arquivo: somaSeqHailst.c
 * Compilação: gcc -std=c99 somaSeqHailst.c -o somaSeqHailst
 * Autor: Matheus Souza 12021EEL021
 */

#include <stdio.h>
#include <stdlib.h>
/*utilizei o metodo de hailstone para fazer os calculos
conforme par ou impar*/
int hailstone(int num){
    int hails;
    if ((num%2)!= 0){
        hails = (num*3)+1;
        return hails;
    }
    if ((num%2)==0){
        hails = num/2;
        return hails;
    }
}
/*aqui usei uma recursão para fazer a soma*/
int somador(int num, int soma){
    if (num != 1){
        soma += hailstone(num);
        somador(hailstone(num), soma);
    }
    if (num == 1){
        soma += num;
        return soma;
    }
    
    
}
int main(void) {
    #if defined(_WIN32) || defined(_WIN64)
        system("chcp 65001"); // troca para UTF-8
    #endif
    int num, soma=num, check;

    printf("Digite um numero inteiro maior que 0: ");
    scanf("%d", &num);
    /*e por fim fiz uma tratativa para somar o primeiro numero
    que o usuario informou*/
    check = somador(num, soma);
    if (check == 1){
        printf("A soma de todos os primos é -> %d", check);
    }
    else
    {
        check += (num-1);
        printf("A soma de todos os primos é -> %d", check);
    }
    

    return EXIT_SUCCESS;
}
