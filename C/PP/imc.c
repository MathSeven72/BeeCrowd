/*
 * Arquivo: imc.c
 * Compilação: gcc -std=c99 imc.c -o imc
 * Autor: Matheus Souza 12021EEL021
 */

#include <stdio.h>
#include <stdlib.h>

int main(void) {
    #if defined(_WIN32) || defined(_WIN64)
        system("chcp 65001"); // troca para UTF-8
    #endif
    
    float peso, altura, imc;

    printf("Qual seu peso em [kg]? ");
    scanf("%f", &peso);
    printf("Qual sua altura em [m]? ");
    scanf("%f", &altura);
    
    imc = peso/(altura*altura);
    if (imc <= 16){    
        printf("%.2f (Perigo de vida)", imc);
    }
    else if (16 > imc && imc <= 17){
        printf("%.2f (Muito abaixo do peso)", imc);
    }
    else if (17 > imc && imc <= 18.5){
        printf("%.2f (Abaixo do peso)", imc);
    }
    else if (18.5 > imc && imc <= 25){
        printf("%.2f (Peso normal)", imc);
    } 
    else if (25 > imc && imc <= 30){
        printf("%.2f (Acima do peso)", imc);
    }
    else if (30 > imc && imc <= 35){
        printf("%.2f (Obesidade grau I)", imc);
    }
    else if (35 > imc && imc <= 40){
        printf("%.2f (Obesidade grau II)", imc);
    }
    else if (imc > 40){
        printf("%.2f (Obesidade grau III)", imc);
    }
    
    return EXIT_SUCCESS;
}
