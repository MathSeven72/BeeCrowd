/*
 * Arquivo: areaTriRet.c
 * Compilação: gcc -std=c99 areaTriRet.c -o areaTriRet
 * Autor: Matheus Souza 12021EEL021
 */

#include <stdio.h>
#include <stdlib.h>
#include <math.h>

float dist(float x1, float x2, float y1, float y2){
    float distEucleudiana;

    distEucleudiana = sqrt(pow(x1-x2, 2)+pow(y1-y2, 2));

    return distEucleudiana;
}

int main(void) {
    #if defined(_WIN32) || defined(_WIN64)
        system("chcp 65001"); // troca para UTF-8
    #endif

    float x1, x2, x3, y1, y2, y3;
    float a, b, c, semiPerimetro, area;
    
    printf("Insira as coordenadas para xA e yA -> ");
    scanf("%f %f", &x1, &y1);
    printf("Insira as coordenadas para xB e yB -> ");
    scanf("%f %f", &x2, &y2);
    
    x3 = x2;
    y3 = y1;
    a = dist(x1, x2, y1, y2);
    b = dist(x3, x2, y3, y2);
    c = dist(x3, x1, y3, y1);
    semiPerimetro =  ((a+b+c)/2);
    area = c*b/2;

    printf("*-*-*-*-*-*-*-*-*\n");
    printf("As coordenadas para xC é %g, e para yC é %g\n", x3, y3);
    printf("*-*-*-*-*-*-*-*-*\n");
    printf("A area total é -> %g", area);

    return EXIT_SUCCESS;
}
