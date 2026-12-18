# Readiness: slice 1

## P1
Nearest: none: no document names a language, and the one limit of the requirements is about who takes the card payments.
Holds: yes: nothing earlier speaks of it.

## P2
Nearest: none: no criterion gives a wait a number of seconds for a test's limit to be set against.
Holds: yes: nothing earlier speaks of it.

## P3
Nearest: none: no earlier document speaks of how packages are installed.
Holds: yes: nothing earlier speaks of it.

## P4
Nearest: A931 "Every payment request to PayRight carries a reference the product makes for that attempt to pay for a renewal"
Nearest: B1 "a request that can be sent again under the same reference without taking money twice"
Holds: yes: the product's own code sends the request with the renewal's reference, and the runtime's fetch sends nothing again by itself.

## P5
Nearest: C7 "It decides nothing."
Holds: yes: a page is written from what the renewal says, and nothing is kept or decided in it.

## Check needs
## P6
Nearest: none: no earlier document speaks of how a test reaches the product.
Holds: yes: nothing earlier speaks of it.

## P7
Nearest: none: no earlier document speaks of how a test reads a page.
Holds: yes: nothing earlier speaks of it.
Installs: yes: cheerio is plain JavaScript, with nothing built for a system: `npm ci` installs it from the lockfile on Linux and macOS alike.

## P8
Nearest: none: no earlier document speaks of a browser driven by the tests.
Holds: yes: nothing earlier speaks of it.
Installs: yes: the package is plain JavaScript and `npm ci` installs it from the lockfile; its browser is installed apart, by the `browser` command, for Linux and macOS each.

## P9
Nearest: none: no earlier document speaks of the code's shape held by a tool.
Holds: yes: nothing earlier speaks of it.
Installs: yes: eslint is plain JavaScript, with nothing built for a system: `npm ci` installs it from the lockfile on Linux and macOS alike.

## Check needs
- eslint 9.17.0: locked: a development dependency the lockfile holds, which the install command installs.

## renew-and-pay / 1
Given: S1, where she presses "Pay £180.00 and renew"; C1 holds her season ticket for this season.
Told: S2 "Your renewal is recorded. Your payment of £180.00 is being taken."
Does: nothing: the words ask nothing more of her.

## renew-and-pay / 2
Given: S1, where she presses "Pay £180.00 and renew", and PayRight's reply refuses the card.
Told: S3 "Your card was refused. Nothing was taken. You can pay with another card."
Does: S3 "Pay £180.00 and renew"

## refund-a-renewal / 1
Given: a renewal paid for from S1, which C1 keeps and S7 lists.
Told: S9 "Refunded: £180.00 was given back to Ada Reyes."
Does: nothing: the words ask nothing more of the office.

## A931
Given: a renewal whose payment request was sent from S1, which C1 keeps with its reference.
Told: S2 "Your payment of £180.00 is being taken."
Does: nothing: the words ask nothing more of her.

## A913
Given: a renewal paid for from S1, and someone in the office who is not the named person, at S7.
Told: S10 "Only Jo Marsh can refund a renewal."
Does: nothing: the words name who can, and ask nothing more of the one who asked.

## A932
Given: a payment request that failed, which C4 records.
Told: not shown: A932 "The record of a failed payment request is one line in the product's log"
Does: nothing: the words ask nothing of a person.

## A933
Given: a change of a renewal payment PayRight tells, which C3 receives.
Told: not shown: C3 "applies it once, and sets aside one older than the state already held, recording that it did"
Does: nothing: the words ask nothing of a person.

## A934
Given: a renewal recorded at S1, whose payment's reply C1 cannot record.
Told: not shown: C1 "When the payment was taken and its reply cannot be recorded, the renewal stays not yet known"
Does: nothing: the words ask nothing of a person.

## A935
Given: stored renewals that C5 cannot read, there when the product starts.
Told: not shown: C5 "At start it refuses records it cannot read, says which, and changes nothing"
Does: nothing: the words ask nothing of a person.

## A936
Given: a season ticket loaded from the office's sheet by C5, with its link code.
Told: not shown: C7 "Knows the subscriber, and each person of the office, by the link they opened"
Does: nothing: the words ask nothing of her.

## A937
Given: a person of the office in the office's file, with the link code of their row.
Told: not shown: C7 "shows the office each renewal with its payment, and who may refund"
Does: nothing: the words ask nothing of them.

## A938
Given: the office's sheet of season tickets, a file of comma-separated values, loaded by C5's one command.
Told: not shown: C5 "Loads the office's sheet of season tickets and its list of the office's people by one command"
Does: nothing: the words ask nothing of a person.

## A939
Given: a season ticket for this season, at S1.
Told: not shown: C1 "It sends her to the provider's card form and takes her back with the card's token"
Does: S1 "Pay £180.00 and renew"

## A940
Given: a season ticket loaded by C5, in each of the states the answer lists.
Told: not shown: C7 "Shows the subscriber her season ticket, by where it stands"
Does: nothing: the words ask nothing of her.

## A941
Given: a payment request C4 sends to PayRight.
Told: not shown: C1 "counts a request as not answered after 10 seconds, and sends one again only when she asks"
Does: nothing: the words ask nothing of a person.

## A942
Given: a payment.updated event PayRight posts to the product's address.
Told: not shown: C4 "receives its events and asks PayRight for the payment each one names"
Does: nothing: the words ask nothing of a person.

## A943
Given: renewals recorded at S1, which C2 lists.
Told: S11 "The renewals show where the payment stands."
Does: S11 "Back to renewals"

## A944
Given: a season ticket loaded by C5, with the last day of its season.
Told: not shown: C1 "It knows this season from the season ticket's last day and the machine's date"
Does: nothing: the words ask nothing of a person.
