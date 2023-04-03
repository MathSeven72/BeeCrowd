/*
 * Arquivo: maxHappyPrime.c
 * Compilação: gcc -std=c99 maxHappyPrime.c -o maxHappyPrime -lm
 * Autor: Matheus Souza 12021EEL021
 */
/*UM AVISO ANTES DE TESTAR ESTE PROGRAMA ELE NÃO ESTA OTIMIZADO 
ENTÃO CASO USE UM NUMERO DE ENTRADA MUITO GRANDE ELE IRÁ CRASHAR*/
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

int ehPrimo (int x){
    int i;
    if (x < 2) return 0;

    for(int i=2; i<= sqrt(x); i++) {
        if ((x%i) == 0) return 0;
    }
    return 1;
}

int ehFeliz(int num) {
    int soma_quadrados;
    while (1) {
        soma_quadrados = 0;
        while (num > 0) {
            int digito = num % 10;
            soma_quadrados += digito * digito;
            num /= 10;
        }
        if (soma_quadrados == 1) {
            return 1;
        }
        else if (soma_quadrados == 4) { // números infelizes sempre entram em um ciclo 4, então podemos interromper a execução nesse ponto
            return 0;
        }
        else {
            num = soma_quadrados;
        }
    }
}
/*aqui ele realiza a verificação para encontrar o maior e mais feliz numero menor ou igual ao digitado pelo usuario*/
int checker(int num){
    int i, max = 0;
    for (i = 0; i <= num ; i++){
        if (ehPrimo(i)){
            if(ehFeliz(i)){
                max = i;
                continue;
            }
        } 
    }
    if (max == 0){
        return 0;
    }
    else{
        return max;
    }
}
int main(void) {
    #if defined(_WIN32) || defined(_WIN64)
        system("chcp 65001"); // troca para UTF-8
    #endif
    int num;
    printf("Escolha um numero maior que 0!\nPara encontrarmos um numero que seja \nMenor ou igual a ele que seja primo e feliz -> ");
    scanf("%d", &num);

    printf("O maior numero primo e feliz menor ou igual à %d é -> %d", num, checker(num));

    return EXIT_SUCCESS;
}
