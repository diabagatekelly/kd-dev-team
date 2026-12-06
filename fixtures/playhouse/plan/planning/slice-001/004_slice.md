# Slice 1: Renew a season ticket and pay for it

## Thin path
A subscriber renews their season ticket and pays for it by card; the office can give the money back.

## Criteria
- **renew-and-pay / 1**: Given Ada Reyes holds a season ticket for this season, when she renews it and pays by card, then she is shown that her renewal is recorded and that her payment is being taken.
- **renew-and-pay / 2**: Given her card is refused, when she pays, then she is told the card was refused and can pay with another.
- **refund-a-renewal / 1**: Given a renewal that was paid for, when the office refunds it, then the subscriber is shown as refunded.

## Needs from outside
- Taking a card payment for a renewal, and giving it back.

## Left for later
- Seeing what is not renewed: slice 2. Usable without it: the office reads the spreadsheet, as today.

## Size
Three criteria.
