Sticky T52A
Author / Autor: madness

ENGLISH

Files

ciphertext.txt contains the ciphertext in Bletchley notation.
wheels.json contains the ten wheel patterns as strings of zeros and ones.
testvector.json contains the example key, plaintext and ciphertext.
hint-en.txt and hint-de.txt contain a hint in English and German.

Use the test vector to check your own implementation.

Conventions

The list xor_wheels gives the wheel on each input line, in line order 1 to 5.
The list start_positions gives the positions before the first character.
Positions start at 1. Read each pin, encrypt the character, then advance every
wheel by one position. At the end of a pattern, continue at position 1.

The value permutation[i] is the output line that receives input line i+1.
The output lines are numbered from 1 to 5. The other five wheels no longer
affect encryption because the relays are stuck.

The Bletchley alphabet is:

    /E4A9SIU3DRJNFCKTZLWHYPQOBG+MXV8

A symbol's index in this string is b1 + 2*b2 + 4*b3 + 8*b4 + 16*b5.
For example, E is 10000 and T is 00001 in line order 1 to 5.

The symbols /, 9, 4, 3, + and 8 represent NUL, space, carriage return,
line feed, figure shift and letter shift. Each one is encrypted and advances
the wheels. A plaintext line break is 43, meaning carriage return followed
by line feed. Remove spaces and line breaks from ciphertext.txt before use.

Submit the six digits of the number in the plaintext. The test vector uses
a separate example key.

DEUTSCH

Dateien

ciphertext.txt enthält den Geheimtext in Bletchley-Notation.
wheels.json enthält die zehn Radmuster als Folgen aus Nullen und Einsen.
testvector.json enthält den Beispielschlüssel mit Klartext und Geheimtext.
hint-de.txt und hint-en.txt enthalten einen Tipp auf Deutsch und Englisch.

Mit dem Testvektor kannst du deine eigene Implementierung prüfen.

Konventionen

Die Liste xor_wheels nennt das Rad für jede Eingangsleitung, von Leitung 1
bis 5. Die Liste start_positions nennt die Stellungen vor dem ersten Zeichen.
Die Positionen beginnen bei 1. Lies die Stifte, verschlüssle das Zeichen und
schalte erst danach jedes Rad um eine Position weiter. Nach dem letzten
Stift eines Musters folgt wieder Position 1.

Der Wert permutation[i] nennt die Ausgangsleitung für Eingangsleitung i+1.
Die Ausgangsleitungen sind von 1 bis 5 nummeriert. Die fünf übrigen Räder
beeinflussen die Verschlüsselung nach dem Defekt nicht mehr.

Das Bletchley-Alphabet lautet:

    /E4A9SIU3DRJNFCKTZLWHYPQOBG+MXV8

Der Index eines Symbols in dieser Zeichenfolge ist
b1 + 2*b2 + 4*b3 + 8*b4 + 16*b5. Damit steht E für 10000 und T für 00001,
jeweils in der Reihenfolge der Leitungen 1 bis 5.

Die Symbole /, 9, 4, 3, + und 8 stehen für NUL, Leerzeichen, Wagenrücklauf,
Zeilenvorschub, Ziffernumschaltung und Buchstabenumschaltung. Jedes dieser
Zeichen wird verschlüsselt und schaltet die Räder weiter. Ein Zeilenwechsel
im Klartext besteht aus den Zeichen 43, also Wagenrücklauf und Zeilenvorschub.
Entferne die sichtbaren Leerzeichen und Zeilenumbrüche aus ciphertext.txt.

Gesucht sind die sechs Ziffern der Zahl im Klartext. Der Testvektor verwendet
einen eigenen Beispielschlüssel.

REFERENCES / REFERENZEN

Frode Weierud: Bletchley Park's Sturgeon
https://www.rutherfordjournal.org/article010106.html

Crypto Museum: T-52 Geheimschreiber
https://www.cryptomuseum.com/crypto/siemens/t52/index.htm

George Lasry: T52 Functional Description and T52 Cryptanalysis
https://mysterytwister.org/media/challenges/add/mtc3-lasry-T52-add.zip

RELATED CHALLENGES / VERWANDTE CHALLENGES

The T52 Sturgeon Challenge, Part 1 (Level 2)
https://mysterytwister.org/challenges/level-2/the-t52-sturgeon-challenge-part-1

The Heavy T52 Sturgeon Challenge, Part 2 (Level 3)
https://mysterytwister.org/challenges/level-3/the-heavy-t52-sturgeon-challenge-part-2
