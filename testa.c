/*
 * Arquivo: testa.c
 * Compilação: gcc -std=c99 testa.c -o testa
 * Autor: testata
 */

#include <stdio.h>
#include <stdlib.h>

int main(void) {
    #if defined(_WIN32) || defined(_WIN64)
        system("chcp 65001"); // troca para UTF-8
    #endif
    int x1, x2, x3, x4, x5, x6, x7;

    x1 = 7;
    x2 = 71%5;
    x3 = 56/5;
    x4 = 27.5/5;
    x5 = 1<<10;
    x6 = (23%2)? 5:-1;
    x7 = ((4>3)&&(3<2)||(2!=1))? 8:7;
    
    printf("x1 -> %d\nx2 -> %d\nx3 -> %d\nx4 -> %d\nx5 -> %d\nx6 -> %d\nx7 -> %d", x1,x2,x3,x4,x5,x6,x7);
    

    return EXIT_SUCCESS;
}
