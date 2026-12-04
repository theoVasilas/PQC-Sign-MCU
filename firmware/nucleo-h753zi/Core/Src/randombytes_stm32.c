#include <stddef.h>
#include <stdint.h>

#include "main.h"
#include "randombytes.h"

extern RNG_HandleTypeDef hrng;


/* ---------- Random bytes ---------- */

int randombytes(uint8_t *output, size_t n)
{
    while (n > 0)
    {
        uint32_t value;

        if (HAL_RNG_GenerateRandomNumber(&hrng, &value) != HAL_OK)
        {
            Error_Handler();

            /* Stop even if Error_Handler is changed to return. */
            while (1)
            {
            }
        }

        for (size_t i = 0; i < sizeof(value) && n > 0; i++)
        {
            *output++ = (uint8_t)value;
            value >>= 8;
            n--;
        }
    }

    return 0;
}