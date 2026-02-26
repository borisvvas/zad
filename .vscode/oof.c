#include "stdio.h"
int main()
{
    int sum = 0;
    int i, j;
    for (i = 0; i < 3; i++)
    {
        for (j = 0; j < 3; j++)
        {
            if (i == j)
            {
                sum += i;
            }
        }
    }
    char ch[30];
    printf("Sum: %d\n", sum);
}