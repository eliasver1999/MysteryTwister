# Letter to the Templars – Part 1 (Bernhard Esslinger, 2012)

**Answer: `JAFFA,RAMLA,JERUSALEM`**

The sentence: *"…you provided our pilgrims with protection on their journeys through the dangerous mountainous regions from **Jaffa** via **Ramla** to **Jerusalem**, thwarting the robbers and thieves."*

## Method

The cipher is a **transposition**: it keeps every letter but reorders them. Spaces are removed, the text is cut into blocks as long as the key, and the letters in each block are rearranged according to the key.

The key has **two digits**, so the blocks are 2 letters long. A 2-letter block can only be:
- **12**: left as it is (no encryption at all), or
- **21**: its two letters swapped.

So there are only **2 possible keys**, and the ciphertext already gives it away: `aJ uq se ym` read pair by pair backwards is `Ja qu es my`.

Decrypting with **21** (swap every pair back) gives the letter at once:

> Jaques my dear friend, Please read this letter in its entirety. It is of utmost importance. As you came to the Holy Land as a young knight, the reign of the crusaders in the region was approaching its end (approx 1270)…

The text is 1,079 letters, an odd number, so the last letter is on its own and stays where it is.

Run it: `python solve.py`
