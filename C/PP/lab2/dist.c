/*
 * Arquivo: dist.c
 * Compilação: gcc -std=c99 dist.c -o dist
 * Autor: Matheus Souza 12021EEL021
 */

#include <stdio.h>
#include <stdlib.h>
#include <math.h>

int main(void) {
    #if defined(_WIN32) || defined(_WIN64)
        system("chcp 65001"); // troca para UTF-8
    #endif

    float xA, xB, yA, yB, distEucleudiana;
    printf("insira valor para xA e yA:");
    scanf("%f %f", &xA, &yA);
    printf("insira valor para xB e yB:");
    scanf("%f %f", &xB, &yB);

    distEucleudiana = sqrt(pow(xA-xB, 2)+pow(yA-yB, 2));

    printf("A distancia da Eucleudiana é -> %g", distEucleudiana);

    return EXIT_SUCCESS;
}
