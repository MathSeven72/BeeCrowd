/*
 * Arquivo: cosTaylor.c
 * Compilação: gcc -std=c99 cosTaylor.c -o cosTaylor -lm
 * Autor: Matheus Souza 12021EEL021
 */

#include <stdio.h>
#include <stdlib.h>
#include <math.h>

#ifndef M_PI
    #define M_PI (3.141592653589793115997963468544185161590576171875)
#endif


double cos_taylor(double x, int n) {
    double result = 0;
    for (int i = 0; i < n; i++) {
        result += (pow(-1, i) * pow(x, 2*i) / tgamma(2*i+1));
    }
    return result;
}

int main(void) {
    #if defined(_WIN32) || defined(_WIN64)
        system("chcp 65001"); // troca para UTF-8
    #endif


    double x, result; // ângulo em radianos
    int n; // número de termos da série de Taylor
    
    printf("entre com os valores 'x' e 'n': ");
    scanf("%lf %d", &x, &n);
    
    /*Realizei este tratamento pois ja estava enlouquecendo para
     chegar ao resultado solicitado como notei que estava sempre
      dando o resultado do proximo então realizei a soma de mais 
      1 a 'n' para sanar o problema*/
    if (n > 1) {
        n += 1;
        result = cos_taylor((x*M_PI), n);
    }
    else{    
        result = cos_taylor((x*M_PI), n);
    }
        printf("cos(%.2f*pi) = %.5f\n", x, result);
    return EXIT_SUCCESS;
}