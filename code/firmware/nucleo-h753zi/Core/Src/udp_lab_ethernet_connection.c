#include "udp_lab_ethernet_connection.h"

#include "lwip/udp.h"
#include <stdio.h>

#define UDP_LAB_PORT 5005U
#define UDP_LAB_MAX_BYTES 128U

static void receive_message(void *arg, struct udp_pcb *pcb, struct pbuf *p,
                            const ip_addr_t *addr, u16_t port)
{
    (void)arg;
    (void)pcb;
    (void)addr;
    (void)port;

    if (p == NULL) {
        return;
    }

    char message[UDP_LAB_MAX_BYTES + 1U];
    const u16_t length = p->tot_len;
    /* Copy across the entire pbuf chain before releasing it back to lwIP. */
    const int valid = length > 0U && length <= UDP_LAB_MAX_BYTES &&
                      pbuf_copy_partial(p, message, length, 0) == length;
    pbuf_free(p);

    if (!valid) {
        printf("UDP RX dropped (%u bytes)\r\n", (unsigned)length);
        return;
    }

    /* Keep each datagram on one UART line, including embedded NUL or ESC. */
    for (u16_t i = 0; i < length; ++i) {
        const unsigned char byte = (unsigned char)message[i];
        if (byte < 0x20U || byte > 0x7EU) {
            message[i] = '.';
        }
    }
    message[length] = '\0';
    printf("UDP RX (%u bytes) %s\r\n", (unsigned)length, message);
}

void udp_lab_ethernet_connection_start(void)
{
    struct udp_pcb *pcb = udp_new();
    if (pcb == NULL) {
        printf("UDP start failed (no free PCB)\r\n");
        return;
    }

    const err_t result = udp_bind(pcb, IP_ADDR_ANY, UDP_LAB_PORT);
    if (result != ERR_OK) {
        udp_remove(pcb);
        printf("UDP bind failed on port %u (lwIP error %d)\r\n",
               UDP_LAB_PORT, (int)result);
        return;
    }

    udp_recv(pcb, receive_message, NULL);
    printf("UDP listening on port %u\r\n", UDP_LAB_PORT);
}
