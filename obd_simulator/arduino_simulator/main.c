#include <avr/io.h>
#include <avr/interrupt.h>
#define RX_BUFF_SIZE 120
#include <string.h>

void UART_init();

volatile char rx_buffer[RX_BUFF_SIZE];
volatile int rx_index = 0;
volatile char received_message[RX_BUFF_SIZE];
volatile int message_ready = 0;

ISR(USART_RX_vect){
    char c = UDR0;
    if(message_ready) return;
    if((c != '\n')&&(c != '\r')&&(rx_index < RX_BUFF_SIZE - 1)){
        rx_buffer[rx_index] = c;
        rx_index++;
    }
    if((c == '\n') || (c== '\r')){
        rx_buffer[rx_index] = '\0';
        rx_index = 0;
        message_ready = 1;
    }
    
}



int main(){
    UART_init();
    DDRB |= (1<<5);
    DDRD &= ~(1<<0);




    while(1){
        const char target[20] = "hello";
        if(message_ready){
            strcpy((char*)received_message , (char*)rx_buffer);
            if(strcmp(received_message ,target) == 0){
                PORTB |= (1<<5);
            }
            else{
                PORTB &= ~(1<<5);
            }
            
            
            
            message_ready = 0;
        }
    }
}


void UART_init(){
    UCSR0B = (1<<7 /*RXCIEN*/) | (1<<4 /*RXEN*/);
    UCSR0C = (1<<1) | (1<<2); // 8 bit no parity
    
    int baud_value = 103;
    UBRR0H = (baud_value >> 8);
    UBRR0L = (baud_value & 0xFF);
    sei();
}