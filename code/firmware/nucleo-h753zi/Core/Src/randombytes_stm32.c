#include <stddef.h>
#include <stdint.h>

#include "main.h"
/* Μόνο η PQClean μετονομάζει τη randombytes σε PQCLEAN_randombytes. */
#ifdef TEST_PREFIX
#include "randombytes.h"
#endif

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

#ifdef TEST_FNDSA
/* Το c-fn-dsa-alt καλεί τη sysrng σε Keygen και Sign και περιμένει 1 για επιτυχία. */
int fndsa_sysrng(void *dst, size_t len)
{
    return randombytes(dst, len) == 0;
}
#endif