# Letter to the Templars – Part 2 (Bernhard Esslinger, 2012)

**Answer: `SUGGESTION`** (key **2341**)

The letter ends: *"Our King Philipp IV is in such deep debt, among others with you, that he is considering this **suggestion**."*

## Method

The same transposition as Part 1, but with a **4-digit key**, so the text is cut into blocks of 4 and the letters inside each block are rearranged. The letters never change, only their order.

**How many keys?** 4 letters can be ordered in 4! = 4·3·2·1 = **24** ways, so there are only 24 keys.

**How to recognise the right one without reading all 24:** in English some letter pairs are very common (TH, HE, IN, ER, AN, RE, ON, AT…). A wrong key scrambles the letters and breaks those pairs. So for each key I count how often the 30 most common English pairs appear in the decryption:

| Key | Common pairs | Start of decryption |
|---|---|---|
| **2341** | **331** | HaveyouconsideredthatourPopeClemens… |
| 3412 | 245 | aveHoucynsioeredthadourtopePlem… |
| 1234 (no change) | 244 | eHavcyouionsederadthrtouePopm… |
| 1243 (worst) | 136 | … |

2341 is far ahead of every other key, and reads as English.

**Key meaning** (as in the challenge's example `messages` + 3142 → `esmsgsae`): digit i says where the i-th letter of a block goes. With 2341 each block is rotated by one place. Decrypting rotates it back: the last letter of each 4-letter block moves to the front.

The text is 845 = 211·4 + 1 letters long. The final letter, the `n` of *suggestion*, has no full block and stays in place.

Run it: `python solve.py`
