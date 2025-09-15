#!/usr/bin/env python3
# alien_riddle.py
# When run it prints a cryptic "unknown language" story about aliens,
# then gives exactly one hint.

import sys
import time
import random

# A long block of invented/assembled "alien" text:
ALIEN_STANZA = [
    "⟟Ⱥŋkẏr • Ŧhæl•Ṙoʋ — Ʉ∂raž'ûn χel'ṗa.",
    "꙰Ⱶɱȯrȷu• ɮa̋'ni • vȯrꙩ • ȿel'qoʒ.",
    "ᛣṬɛ̤•ɬɪnↆ • ɱu'ra • ša-lu'kȯ.",
    "⨷ Ʉn•kɑ'le — ɱoṙ•tæ šēn•ꝑa.",
    "ẞra·ku • ȶhȧ • ᵹőr•ėn • Ɂu'lu.",
    "∰ Their paths — woven under a sky of glass and memory.",
    "⟟⟟⟟",
    "• ɮȳ • ɱeo•ra • ȷűl•ṙa — they harvest echoes of quiet storms.",
    "• ȿel'qoʒ • bind • the bones of cities to songs of stone.",
    "• Ʉn•kɑ'le • sleep in vaults of drifting light and count the slow hours of roots.",
    "• ɱoṙ•tæ • speak with shadows that trade names like seasons.",
    "⟟⟟⟟",
    "ˑ Ʉv • ɸar'zu • ȶhę • ɮra'nu — the way they dine is by giving back the things they take.",
    "ˑ ɮa̋'ni • ȿel'qoʒ • ɱu'ra • Ʉn•kɑ'le • ȷűl•ṙa.",
    "• In the thin light between days they remember a blue ocean that was once a promise.",
    "⟟⟟⟟",
    "᚛ ɬɪn•Ṙu — so the story loops, shuffled like cards in a hand no one holds anymore."
]

HINT = "Hint: pay attention to repeated small words — one of them maps to 'home'."

def slow_print(text, delay=0.01, jitter=0.005):
    """Print characters slowly to make the output feel cryptic."""
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay + random.uniform(-jitter, jitter))
    sys.stdout.write("\n")
    sys.stdout.flush()

def dramatic_pause(sec=0.6):
    """Short pause between stanzas for atmosphere."""
    time.sleep(sec)

def main():
    # Title flourish
    print("\n" + "="*60)
    print("  ✦  A Fragment — language unknown  ✦".center(60))
    print("="*60 + "\n")
    time.sleep(0.6)

    # Print the alien stanzas with slow, dramatic pacing
    for line in ALIEN_STANZA:
        # Occasionally print one line a bit faster for contrast
        if random.random() < 0.12:
            slow_print(line, delay=0.006, jitter=0.004)
        else:
            slow_print(line, delay=0.012, jitter=0.007)
        dramatic_pause(0.25)

    # One hint — exactly one line, plainly in English
    print("\n" + "-"*60 + "\n")
    # Make sure we give exactly one hint and nothing else
    slow_print(HINT, delay=0.02, jitter=0.01)
    print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()
