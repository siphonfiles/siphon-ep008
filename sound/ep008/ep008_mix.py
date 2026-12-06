"""Ep. 008 ("Billions Stolen. Bitcoin Never Broke.") sound plan, same engine as ep. 001-007.
Thomas lines (i1-i3, a11, a12, b10, c6, d1, d7, e1, e4, e11, f1, f7, g8) are always dry: every music stop is a
fade that ends before them. Usage: python3 sound/ep008/ep008_mix.py <voice_dir> <out.wav>  (+ <out>.timeline.json)"""
import json, os, sys
import numpy as np
from scipy.io import wavfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import episode_mix as EM  # noqa: E402
from sting_design import SR  # noqa: E402

V = lambda i, p=0.5: [("voice", i), ("pause", p)]
H = lambda i, p=0.8: [("voice", i), ("hit",), ("pause", p)]
SECTION = 1.2
FADE = ("music", "fade:4.0", -2.8)

P = []
# TEASER
P += [("level", "teaser"), ("music", "full"), ("pause", 1.2)]
P += H("t1", .9) + [("card", 1.6)] + H("t2", .9) + H("t3", .9) + H("t4", .8) + H("t5", .9) + H("t6", .9)
P += [("voice", "t7"), ("pause", .25), ("hit",), ("music", "fade")]
P += [("pause", 1.4), ("drop",), ("card", 4.6)]                                   # title
# THOMAS (intro, dry)
P += V("i1", .5) + V("i2", .6) + [("voice", "i3"), ("hit",), ("pause", SECTION + .4)]
# ACT 1: TWENTY MINUTES (Binance)
P += [("card", 2.4), ("level", "narration"), ("music", "drums@3")] \
    + V("a1", .7) + H("a2", .7) + [("voice", "a3"), ("hit",), ("pause", .3), ("card", 2.2)] + V("a4", .7) + V("a4b", .9) \
    + [("music", "pulse")] + V("a5", .8) + V("a6", .7) + V("a7", .7) + H("a8", .8) + V("a9", .8) + V("a10", .7) \
    + [("voice", "a10b")] + [FADE] + [("pause", .9)] + V("a11", .6) + V("a12", SECTION)
# ACT 2: THREE DOORS (Mt. Gox, Bitfinex, Bybit)
P += [("hit",), ("card", 2.8), ("track", "heist"), ("level", "narration"), ("music", "pulse@3")] \
    + V("b1", .6) + H("b2", .7) + V("b2b", .7) + V("b3", .7) + [("voice", "b4"), ("hit",), ("pause", .9)] + V("b5", .9) \
    + H("b6", .7) + V("b7", .7) + V("b7b", .9) + V("b8", .6) + V("b9", .6) + V("b9b", .9) + V("b9c", .7) \
    + [("voice", "b9d")] + [FADE] + [("pause", .9)] + V("b10", SECTION)
# ACT 3: THE WEAK KEY (Coldcard)
P += [("hit",), ("card", 2.6), ("track", "memory_piano"), ("level", "feature"), ("music", "full@3")] \
    + V("c1", .8) + V("c2", .7) + H("c3", .8) + V("c4", .7) + [("voice", "c5")] + [FADE] + [("pause", .9)] \
    + [("voice", "c6"), ("hit",), ("pause", SECTION)]
# ACT 4: THE TWO REAL BREAKS (2010, 2018)
P += [("card", 2.6)] + V("d1", .7) \
    + [("track", "vault_run"), ("level", "narration"), ("music", "drums@3")] \
    + H("d2", .8) + V("d3", .7) + V("d4", .6) + V("d4b", .9) + V("d5", .7) + V("d5b", .6) + [("voice", "d6")] + [FADE] \
    + [("pause", .9)] + V("d7", SECTION)
# ACT 5: THE PUZZLE
P += [("hit",), ("card", 2.6)] + V("e1", .7) + V("e1b", .7) + V("e1c", .7) + V("e2", .7) + V("e3", .8) + V("e4", .8) \
    + [("track", "heist"), ("level", "narration"), ("music", "pulse@3")] \
    + V("e5", .6) + V("e6", .7) + V("e6b", .9) + V("e7", .7) + H("e8", .9) + V("e9", .7) + [("voice", "e10")] + [FADE] \
    + [("pause", .9)] + V("e11", .7) + [("voice", "e12"), ("hit",), ("pause", SECTION)]
# ACT 6: THE OPEN QUESTION (quantum)
P += [("hit",), ("card", 2.8)] + V("f1", .7) \
    + [("track", "memory_piano"), ("level", "narration"), ("music", "pulse@3")] \
    + V("f2", .7) + V("f3", .7) + V("f3b", .8) + V("f4", .7) + V("f5", .8) + [("voice", "f6")] + [FADE] \
    + [("pause", .9)] + V("f7", .8) + H("f8", SECTION)
# FINALE
P += [("card", 2.4), ("track", "heist"), ("level", "key"), ("music", "full@3")] \
    + V("g1", .9) + V("g2", .9) + V("g3", .8) + V("g4", .9) + V("g5", .9) + V("g6", 1.0) + [("voice", "g7")] + [FADE] \
    + [("pause", 1.0)] + V("g8", 1.2) + [("pause", EM.END_FADE + 0.5)]
PLAN = P

if __name__ == "__main__":
    mix, total = EM.render(sys.argv[1], PLAN)
    wavfile.write(sys.argv[2], SR, (np.stack([mix, mix], 1) * 32767).astype(np.int16))
    json.dump(EM.LAST_TIMELINE, open(os.path.splitext(sys.argv[2])[0] + ".timeline.json", "w"), indent=1)
    print("wrote", sys.argv[2], f"{total:.1f}s")
