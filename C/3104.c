#include <stdio.h>

int divisao_longa(char* A, int B)
{
    int resto = 0;
    int i = 0;
    while (A[i] != '\0')
    {
        resto = (resto * 10 + (A[i] - '0')) % B;
        i++;
    }
    return resto;
}

int main()
{
    char A[100001];
    int B;

    scanf("%s", A);
    scanf("%d", &B);

    int resto = divisao_longa(A, B);

    printf("%d\n", resto);

    return 0;
}
/*ta errado*/