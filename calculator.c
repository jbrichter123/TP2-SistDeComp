#include <stdio.h>
#include <stdlib.h>

extern int procesar_valor(float valor);

int* calculator(float arr[], int size)
{

	int* arrInt = malloc(size * sizeof(int));
	if (arrInt == NULL) {
		printf("Error: No se pudo asignar memoria.\n");
		return NULL;
	}

	for (int i = 0; i < size; i++)
	{
		arrInt[i] = procesar_valor(arr[i]);
	}

	return arrInt;
}
