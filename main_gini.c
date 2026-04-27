#include <stdio.h>

int main() {
    FILE *f = fopen("gini.txt", "r");

    if (f == NULL) {
        printf("Error al abrir el archivo\n");
        return 1;
    }

    int gini;
    fscanf(f, "%d", &gini);
    fclose(f);

    int resultado = gini + 1;

    printf("GINI original: %d\n", gini);
    printf("GINI + 1: %d\n", resultado);

    return 0;
}
