========================================================================
  ENSEMBLE CLASSIFICATION — MULTI-METHOD GILGAMESH IDENTIFICATION
  Fragments scored: 99
  Runtime: 50s
========================================================================

Methods combined:
  M1: Standard n-gram overlap (length-weighted, all-corpus ranking)
  M2: TF-IDF weighted n-gram (downweights common signs)
  M3: Gilgamesh-distinctive vocabulary (signs overrepresented in Gilgamesh)
  M4: Metadata (provenance, script, genre, description)

Scoring: Weighted combination with agreement bonus.
VERY HIGH = ensemble >= 65% AND 3+ methods agree
HIGH = ensemble >= 50% AND 2+ methods agree

VALIDATION: K.19276 (known Gilgamesh)
  Ensemble: 83% | Methods agreeing: 4/4
  M1 std rank: #1 | M2 tfidf rank: #1
  M3 vocab hits: 6 | M4 meta: 0.60

VALIDATION: K.18518 (known Gilgamesh)
  Ensemble: 61% | Methods agreeing: 3/4
  M1 std rank: #1 | M2 tfidf rank: #1
  M3 vocab hits: 2 | M4 meta: 0.60

VALIDATION: K.12042 (known Gilgamesh)
  Ensemble: 59% | Methods agreeing: 3/4
  M1 std rank: #1 | M2 tfidf rank: #1
  M3 vocab hits: 1 | M4 meta: 0.60

VALIDATION: F.22 (known Gilgamesh)
  Ensemble: 42% | Methods agreeing: 3/4
  M1 std rank: #1 | M2 tfidf rank: #1
  M3 vocab hits: 1 | M4 meta: 0.20

RULED OUT: K.18518 (scholar noted 'not Gilgamesh')
  Ensemble: 61% — FALSE POSITIVE EXAMPLE

  ★★ BM.99247   Ensemble: 62%   [HIGH] (4/4 methods)
    Description: Part of a clay tablet, 4 + 6 lines of inscription, Neo-Assyrian. A letter or a c
    Collection: Kuyunjik | Best tablet match: I
    M1 Standard:  Gilg rank #1, top-5: 2/5, score: 0.809
    M2 TF-IDF:    Gilg rank #1, top-5: 2/5, score: 48.647
    M2 #1 match:  /L/1/4/SB/I ← GILGAMESH
    M3 Vocabulary: 3 distinctive signs (score: 0.178)
       Top signs: ABZ296(1.0x), ABZ86(0.6x), ABZ334(0.6x)
    M4 Metadata:  0.50
       Kuyunjik provenance (+0.3)
       Neo-Assyrian script (+0.1)
       No genre (unclassified, +0.1)
    Link: https://www.ebl.lmu.de/library/BM.99247

  ★★ 1902,0510.32   Ensemble: 60%   [HIGH] (4/4 methods)
    Description: Fragment of a clay tablet, 5 lines of inscription, Neo-Assyrian. Part of a legen
    Collection: Kuyunjik | Best tablet match: VI
    M1 Standard:  Gilg rank #2, top-5: 4/5, score: 0.548
    M2 TF-IDF:    Gilg rank #2, top-5: 3/5, score: 146.334
    M2 #1 match:  /L/2/9/SB/-
    M3 Vocabulary: 5 distinctive signs (score: 0.156)
       Top signs: ABZ230(1.5x), ABZ296(1.0x), ABZ297(0.7x), ABZ86(0.6x), ABZ334(0.6x)
    M4 Metadata:  0.60
       Kuyunjik provenance (+0.3)
       Neo-Assyrian script (+0.1)
       Literary genre (+0.2)
    Link: https://www.ebl.lmu.de/library/1902,0510.32

  ★★ K.14632   Ensemble: 57%   [HIGH] (4/4 methods)
    Description: Fragment of a clay tablet; from left side. letter, 7 lines of inscription, Neo-A
    Collection: Kuyunjik | Best tablet match: XI
    M1 Standard:  Gilg rank #1, top-5: 3/5, score: 0.541
    M2 TF-IDF:    Gilg rank #1, top-5: 2/5, score: 72.262
    M2 #1 match:  /L/1/4/SB/XI ← GILGAMESH
    M3 Vocabulary: 3 distinctive signs (score: 0.162)
       Top signs: ABZ353(1.2x), ABZ296(1.0x), ABZ399(0.5x)
    M4 Metadata:  0.20
       Kuyunjik provenance (+0.3)
       Neo-Assyrian script (+0.1)
       Non-literary genre (-0.2)
    Link: https://www.ebl.lmu.de/library/K.14632

  ★★ K.17302   Ensemble: 57%   [HIGH] (3/4 methods)
    Description: Omens in large, coarse script. Neo-Assyrian.
    Collection: Kuyunjik | Best tablet match: I
    M1 Standard:  Gilg rank #1, top-5: 3/5, score: 0.523
    M2 TF-IDF:    Gilg rank #1, top-5: 2/5, score: 68.293
    M2 #1 match:  /L/1/4/SB/I ← GILGAMESH
    M3 Vocabulary: 1 distinctive signs (score: 0.099)
       Top signs: ABZ230(1.5x)
    M4 Metadata:  0.60
       Kuyunjik provenance (+0.3)
       Neo-Assyrian script (+0.1)
       Literary genre (+0.2)
    Notes: Omens liver?

Big coarse script
    Link: https://www.ebl.lmu.de/library/K.17302

  ★★ K.13011   Ensemble: 56%   [HIGH] (3/4 methods)
    Description: Fragment of a clay tablet, 6 lines of inscription. Neo-Assyrian.
    Collection: Kuyunjik | Best tablet match: XI
    M1 Standard:  Gilg rank #1, top-5: 3/5, score: 0.519
    M2 TF-IDF:    Gilg rank #1, top-5: 3/5, score: 67.281
    M2 #1 match:  /L/1/4/SB/XI ← GILGAMESH
    M3 Vocabulary: 2 distinctive signs (score: 0.103)
       Top signs: ABZ99(0.9x), ABZ86(0.6x)
    M4 Metadata:  0.40
       Kuyunjik provenance (+0.3)
       Neo-Assyrian script (+0.1)
    Link: https://www.ebl.lmu.de/library/K.13011

  ★★ 1891,0509.54   Ensemble: 54%   [HIGH] (3/4 methods)
    Description: Fragment of a clay tablet, 6 lines of inscription, Neo-Assyrian. Fragment of the
    Collection: Kuyunjik | Best tablet match: XI
    M1 Standard:  Gilg rank #1, top-5: 2/5, score: 0.656
    M2 TF-IDF:    Gilg rank #1, top-5: 2/5, score: 94.876
    M2 #1 match:  /L/1/4/SB/XI ← GILGAMESH
    M3 Vocabulary: 1 distinctive signs (score: 0.032)
       Top signs: ABZ334(0.6x)
    M4 Metadata:  0.60
       Kuyunjik provenance (+0.3)
       Neo-Assyrian script (+0.1)
       Literary genre (+0.2)
    Notes: Erra V [PC]
    Link: https://www.ebl.lmu.de/library/1891,0509.54

  ★★ K.15525   Ensemble: 53%   [HIGH] (3/4 methods)
    Description: Fragment of a clay tablet; from middle. (?) mythological. 7 + 1 lines of inscrip
    Collection: Kuyunjik | Best tablet match: I
    M1 Standard:  Gilg rank #2, top-5: 2/5, score: 0.528
    M2 TF-IDF:    Gilg rank #1, top-5: 2/5, score: 70.548
    M2 #1 match:  /L/1/4/SB/I ← GILGAMESH
    M3 Vocabulary: 2 distinctive signs (score: 0.066)
       Top signs: ABZ334(0.6x), ABZ298(0.5x)
    M4 Metadata:  0.75
       Kuyunjik provenance (+0.3)
       Neo-Assyrian script (+0.1)
       Literary genre (+0.2)
       Described as mythological/literary (+0.15)
    Notes: double column ruling
    Link: https://www.ebl.lmu.de/library/K.15525

  ★★ K.6489   Ensemble: 53%   [HIGH] (3/4 methods)
    Description: Fragment of a clay tablet, 8 lines of inscription. Neo-Assyrian.
    Collection: Kuyunjik | Best tablet match: I
    M1 Standard:  Gilg rank #1, top-5: 2/5, score: 0.508
    M2 TF-IDF:    Gilg rank #1, top-5: 2/5, score: 80.230
    M2 #1 match:  /L/1/4/SB/I ← GILGAMESH
    M3 Vocabulary: 1 distinctive signs (score: 0.067)
       Top signs: ABZ353(1.2x)
    M4 Metadata:  0.50
       Kuyunjik provenance (+0.3)
       Neo-Assyrian script (+0.1)
       No genre (unclassified, +0.1)
    Link: https://www.ebl.lmu.de/library/K.6489

  ★★ BM.44306   Ensemble: 52%   [HIGH] (3/4 methods)
    Description: Incantation.
    Collection: Babylon | Best tablet match: X
    M1 Standard:  Gilg rank #1, top-5: 3/5, score: 0.516
    M2 TF-IDF:    Gilg rank #1, top-5: 3/5, score: 86.676
    M2 #1 match:  /L/1/4/SB/X ← GILGAMESH
    M3 Vocabulary: 2 distinctive signs (score: 0.085)
       Top signs: ABZ99(0.9x), ABZ297(0.7x)
    M4 Metadata:  0.25
       Babylon provenance (+0.15)
       No genre (unclassified, +0.1)
    Link: https://www.ebl.lmu.de/library/BM.44306

  ★★ K.21645   Ensemble: 52%   [HIGH] (3/4 methods)
    Description: Late Babylonian. Literary/religious?
    Collection: Kuyunjik | Best tablet match: VIII
    M1 Standard:  Gilg rank #1, top-5: 1/5, score: 0.584
    M2 TF-IDF:    Gilg rank #1, top-5: 1/5, score: 66.736
    M2 #1 match:  /L/1/4/SB/VIII ← GILGAMESH
    M3 Vocabulary: 1 distinctive signs (score: 0.073)
       Top signs: ABZ99(0.9x)
    M4 Metadata:  0.70
       Kuyunjik provenance (+0.3)
       Late Babylonian script (+0.05)
       Literary genre (+0.2)
       Described as mythological/literary (+0.15)
    Notes: Bab. script
    Link: https://www.ebl.lmu.de/library/K.21645

  ★★ K.19610   Ensemble: 52%   [HIGH] (3/4 methods)
    Description: Uncertain. Neo-Assyrian.
    Collection: Kuyunjik | Best tablet match: XI
    M1 Standard:  Gilg rank #1, top-5: 1/5, score: 0.591
    M2 TF-IDF:    Gilg rank #1, top-5: 2/5, score: 50.541
    M2 #1 match:  /L/1/4/SB/XI ← GILGAMESH
    M3 Vocabulary: 0 distinctive signs (score: 0.000)
    M4 Metadata:  0.60
       Kuyunjik provenance (+0.3)
       Neo-Assyrian script (+0.1)
       No genre (unclassified, +0.1)
       Described as uncertain/unidentified (+0.1)
    Link: https://www.ebl.lmu.de/library/K.19610

  ★★ K.17554   Ensemble: 51%   [HIGH] (3/4 methods)
    Description: Omens? Neo-Assyrian.
    Collection: Kuyunjik | Best tablet match: XI
    M1 Standard:  Gilg rank #1, top-5: 1/5, score: 0.532
    M2 TF-IDF:    Gilg rank #1, top-5: 1/5, score: 84.619
    M2 #1 match:  /L/1/4/SB/XI ← GILGAMESH
    M3 Vocabulary: 2 distinctive signs (score: 0.135)
       Top signs: ABZ166(1.8x), ABZ296(1.0x)
    M4 Metadata:  0.60
       Kuyunjik provenance (+0.3)
       Neo-Assyrian script (+0.1)
       Literary genre (+0.2)
    Link: https://www.ebl.lmu.de/library/K.17554

  ★★ K.18028   Ensemble: 51%   [HIGH] (3/4 methods)
    Description: Uncertain. Neo-Assyrian.
    Collection: Kuyunjik | Best tablet match: XI
    M1 Standard:  Gilg rank #1, top-5: 3/5, score: 0.667
    M2 TF-IDF:    Gilg rank #2, top-5: 2/5, score: 63.706
    M2 #1 match:  /Mag/1/1/SB/II
    M3 Vocabulary: 1 distinctive signs (score: 0.053)
       Top signs: ABZ297(0.7x)
    M4 Metadata:  0.60
       Kuyunjik provenance (+0.3)
       Neo-Assyrian script (+0.1)
       No genre (unclassified, +0.1)
       Described as uncertain/unidentified (+0.1)
    Notes: cf. K.18053
    Link: https://www.ebl.lmu.de/library/K.18028

  ★★ K.19851   Ensemble: 51%   [HIGH] (3/4 methods)
    Description: Bilingual Eršaḫunga, Maul p. 181-182*. Neo-Assyrian.
    Collection: Kuyunjik | Best tablet match: X
    M1 Standard:  Gilg rank #1, top-5: 3/5, score: 0.569
    M2 TF-IDF:    Gilg rank #3, top-5: 2/5, score: 55.283
    M2 #1 match:  /L/1/2/SB/VI
    M3 Vocabulary: 1 distinctive signs (score: 0.044)
       Top signs: ABZ86(0.6x)
    M4 Metadata:  0.60
       Kuyunjik provenance (+0.3)
       Neo-Assyrian script (+0.1)
       Literary genre (+0.2)
    Notes: Erš. 181-2; cf. K.17022 (not same tablet)
    Link: https://www.ebl.lmu.de/library/K.19851

  ★★ K.16114   Ensemble: 51%   [HIGH] (3/4 methods)
    Description: Fragment of a clay tablet; letter. 8 lines of inscription, Late Babylonian.
    Collection: Kuyunjik | Best tablet match: I
    M1 Standard:  Gilg rank #1, top-5: 2/5, score: 0.544
    M2 TF-IDF:    Gilg rank #1, top-5: 2/5, score: 50.420
    M2 #1 match:  /L/1/4/SB/I ← GILGAMESH
    M3 Vocabulary: 0 distinctive signs (score: 0.000)
    M4 Metadata:  0.45
       Kuyunjik provenance (+0.3)
       Late Babylonian script (+0.05)
       No genre (unclassified, +0.1)
    Link: https://www.ebl.lmu.de/library/K.16114

  ★★ Rm-II.489   Ensemble: 50%   [HIGH] (3/4 methods)
    Description: Fragment of a clay tablet, colophon, 2 lines of inscription, Late Babylonian.
    Collection: Kuyunjik | Best tablet match: XI
    M1 Standard:  Gilg rank #1, top-5: 2/5, score: 0.508
    M2 TF-IDF:    Gilg rank #1, top-5: 1/5, score: 54.620
    M2 #1 match:  /L/1/4/SB/XI ← GILGAMESH
    M3 Vocabulary: 0 distinctive signs (score: 0.000)
    M4 Metadata:  0.55
       Kuyunjik provenance (+0.3)
       Late Babylonian script (+0.05)
       Literary genre (+0.2)
    Link: https://www.ebl.lmu.de/library/Rm-II.489

  ★★ Sm.2094   Ensemble: 50%   [HIGH] (3/4 methods)
    Description: Fragment of a clay cylinder, 7 lines of inscription, Neo-Assyrian. Fragment out 
    Collection: Kuyunjik | Best tablet match: XI
    M1 Standard:  Gilg rank #1, top-5: 2/5, score: 0.642
    M2 TF-IDF:    Gilg rank #1, top-5: 2/5, score: 92.169
    M2 #1 match:  /L/1/4/SB/XI ← GILGAMESH
    M3 Vocabulary: 1 distinctive signs (score: 0.036)
       Top signs: ABZ86(0.6x)
    M4 Metadata:  0.40
       Kuyunjik provenance (+0.3)
       Neo-Assyrian script (+0.1)
    Notes: Sargon? R.B. [WGL]
    Link: https://www.ebl.lmu.de/library/Sm.2094

  ★★ BM.39420   Ensemble: 50%   [HIGH] (3/4 methods)
    Description: Bilingual incantation.
    Collection: Babylon | Best tablet match: III
    M1 Standard:  Gilg rank #1, top-5: 3/5, score: 0.503
    M2 TF-IDF:    Gilg rank #1, top-5: 2/5, score: 79.222
    M2 #1 match:  /L/1/4/SB/III ← GILGAMESH
    M3 Vocabulary: 2 distinctive signs (score: 0.111)
       Top signs: ABZ296(1.0x), ABZ99(0.9x)
    M4 Metadata:  0.25
       Babylon provenance (+0.15)
       No genre (unclassified, +0.1)
    Link: https://www.ebl.lmu.de/library/BM.39420

  ★★ K.15172   Ensemble: 50%   [HIGH] (3/4 methods)
    Description: Fragment of a clay tablet; from lower edge.historical, 2 lines of inscription, N
    Collection: Kuyunjik | Best tablet match: I
    M1 Standard:  Gilg rank #1, top-5: 2/5, score: 0.547
    M2 TF-IDF:    Gilg rank #1, top-5: 2/5, score: 75.991
    M2 #1 match:  /L/1/4/SB/I ← GILGAMESH
    M3 Vocabulary: 1 distinctive signs (score: 0.032)
       Top signs: ABZ334(0.6x)
    M4 Metadata:  0.40
       Kuyunjik provenance (+0.3)
       Neo-Assyrian script (+0.1)
    Link: https://www.ebl.lmu.de/library/K.15172

  ★★ Sm.464   Ensemble: 50%   [HIGH] (3/4 methods)
    Description: Fragment of a clay tablet, report, 21 + 4 lines of inscription, Late Babylonian.
    Collection: Kuyunjik | Best tablet match: XI
    M1 Standard:  Gilg rank #1, top-5: 1/5, score: 0.541
    M2 TF-IDF:    Gilg rank #1, top-5: 2/5, score: 97.206
    M2 #1 match:  /L/1/4/SB/XI ← GILGAMESH
    M3 Vocabulary: 2 distinctive signs (score: 0.098)
       Top signs: ABZ170(1.4x), ABZ298(0.5x)
    M4 Metadata:  0.45
       Kuyunjik provenance (+0.3)
       Late Babylonian script (+0.05)
       No genre (unclassified, +0.1)
    Notes: "ganz verwaschen und kaum [?] mehr zu entziffern; babylonische Schrift, 21 + 4 Zeilen, beginnt nach 
    Link: https://www.ebl.lmu.de/library/Sm.464

------------------------------------------------------------------------
  MEDIUM CONFIDENCE — 47 fragments (not shown in detail)
------------------------------------------------------------------------