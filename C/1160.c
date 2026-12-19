#include <stdio.h>

int main() {
    int cases;
    scanf("%d", &cases);

    for (int i = 0; i < cases; i++) {
        int Pa, Pb;
        double G1, G2;
        scanf("%d %d %lf %lf", &Pa, &Pb, &G1, &G2);

        int count = 0;
        while (Pa <= Pb) {
            Pa += (Pa * G1) / 100;
            Pb += (Pb * G2) / 100;
            count++;
            if (count > 100) {
                break;
            }
        }

        if (count > 100) {
            printf("Mais de 1 seculo.\n");
        } else {
            printf("%d anos.\n", count);
        }
    }

    return 0;
}