"""Upper bound on the information that the choice of genetic code table could carry.

64 codons, each assigned one of 21 meanings (20 amino acids or stop).
Prints JSON.
"""
import json
import math

CODONS = 64
MEANINGS = 21

print(json.dumps({"bits": CODONS * math.log2(MEANINGS)}))
