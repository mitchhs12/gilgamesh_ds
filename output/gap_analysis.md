# Gap analysis from the original search

This historical export shows the text around each gap. The candidates shown
for a gap are ranked against the **whole tablet**. Repeated lists do not
indicate matches to individual missing lines. The genre checks used live
metadata. Run `python scripts/gap_matcher.py` to repeat them against eBL.
See [the final report](final_report.md) for the current reference checks.

```text
========================================================================
  GILGAMESH GAP ANALYSIS
  67 gaps spanning 138 missing lines
  943 literary/unclassified candidate fragments
  95 non-literary fragments filtered out
  8 of the 1,046 eligible fragments have no saved genre result
========================================================================

------------------------------------------------------------------------
  GAP: Tablet I, line 78
------------------------------------------------------------------------
  Context before gap:
    mārat qur[ādi hīra]t e[ṭli]
    tazzimtašina i[štenem]mâ iš[tar]
    [il]ū šamāmī bēl zikr[i]
    (EN: The gods of heaven, lords of  initiative ,)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    tultabšī-mā rīma kadra [in]a uruk supūri
    ul īši šāninam-ma tebû kakkūšu
    ina pukki šutbû rūʾūšu
    (EN: ‘Have you bred, indeed, a savage wild bull in Uruk-the-Sheepfold?)

  Candidate fragments by tablet (195 for Tablet I):

    [UNID] K.6489 — overlap: 42 ngrams, score: 0.508, lines: 9
           desc: Fragment of a clay tablet, 8 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.6489
    [UNID] K.15525 — overlap: 40 ngrams, score: 0.529, lines: 7
           desc: Fragment of a clay tablet; from middle. (?) mythological. 7 
           view: https://www.ebl.lmu.de/library/K.15525
    [UNID] K.15172 — overlap: 36 ngrams, score: 0.547, lines: 4
           desc: Fragment of a clay tablet; from lower edge.historical, 2 lin
           view: https://www.ebl.lmu.de/library/K.15172
    [UNID] K.20178 — overlap: 36 ngrams, score: 0.532, lines: 8
           desc: Hymn or Neo-Assyrian royal inscription.
           view: https://www.ebl.lmu.de/library/K.20178
    [UNID] K.17302 — overlap: 36 ngrams, score: 0.523, lines: 12
           desc: Omens in large, coarse script. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17302
    [UNID] K.15069 — overlap: 35 ngrams, score: 0.714, lines: 5
           desc: Fragment of a clay tablet; from middle. historical ?, 4 line
           view: https://www.ebl.lmu.de/library/K.15069
    [UNID] HS.721 — overlap: 35 ngrams, score: 0.632, lines: 4
           desc: legal/administrative
           view: https://www.ebl.lmu.de/library/HS.721
    [UNID] K.16348 — overlap: 34 ngrams, score: 0.504, lines: 5
           desc: Fragment of a clay tablet; top right corner. prayer or incan
           view: https://www.ebl.lmu.de/library/K.16348
    [UNID] BM.99247 — overlap: 28 ngrams, score: 0.809, lines: 12
           desc: Part of a clay tablet, 4 + 6 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/BM.99247
    [UNID] Sm.1184 — overlap: 28 ngrams, score: 0.564, lines: 7
           desc: Fragment of a clay tablet, few characters of 7 lines of insc
           view: https://www.ebl.lmu.de/library/Sm.1184
    [UNID] K.16114 — overlap: 28 ngrams, score: 0.544, lines: 18
           desc: Fragment of a clay tablet; letter. 8 lines of inscription, L
           view: https://www.ebl.lmu.de/library/K.16114
    [UNID] K.19580 — overlap: 27 ngrams, score: 0.510, lines: 7
           desc: Neo-Assyrian royal inscription.
           view: https://www.ebl.lmu.de/library/K.19580
    [UNID] K.19424 — overlap: 25 ngrams, score: 0.598, lines: 7
           desc: Administrative/legal? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19424
    [UNID] 1884,0211.654 — overlap: 25 ngrams, score: 0.580, lines: 4
           view: https://www.ebl.lmu.de/library/1884,0211.654
    [UNID] K.18152 — overlap: 25 ngrams, score: 0.567, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18152
    ... and 180 more

------------------------------------------------------------------------
  GAP: Tablet II, lines 26–27 (2 lines)
------------------------------------------------------------------------
  Context before gap:
    [enkīdu] aš[ib] maharša [ittaš]qū?
    (EN: [Enkidu] was sitting before her, […] …)
  >>> 2 LINE(S) MISSING <<<
  Context after gap:
    nanzi[h nēbeha? ... ]
    ammīni itti n[ammaššê tarappud ṣēra]
    mitluk(u) ramānīšu ... [ ... ]
    (EN: be g[irt  with a waistband  …!])

  Candidate fragments by tablet (52 for Tablet II):

    [UNID] F.22 — overlap: 40 ngrams, score: 0.639, lines: 12
           view: https://www.ebl.lmu.de/library/F.22
    [UNID] K.13674 — overlap: 30 ngrams, score: 0.516, lines: 8
           desc: Fragment of a clay tablet, 6 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.13674
    [UNID] Sp.701 — overlap: 25 ngrams, score: 0.774, lines: 3
           view: https://www.ebl.lmu.de/library/Sp.701
    [UNID] K.18079 — overlap: 22 ngrams, score: 0.634, lines: 4
           desc: Listing of gods in sequence. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18079
    [UNID] K.20843 — overlap: 19 ngrams, score: 0.794, lines: 6
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20843
    [UNID] K.21742 — overlap: 19 ngrams, score: 0.514, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21742
    [UNID] K.14807 — overlap: 18 ngrams, score: 0.763, lines: 6
           desc: Fragment of a clay tablet; from left side. (?) explanatory l
           view: https://www.ebl.lmu.de/library/K.14807
    [UNID] BM.33654 — overlap: 18 ngrams, score: 0.556, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.33654
    [UNID] BM.82849 — overlap: 18 ngrams, score: 0.534, lines: 6
           desc: Clay tablet; fragment; school exercise with god list; Late B
           view: https://www.ebl.lmu.de/library/BM.82849
    [UNID] BM.44198 — overlap: 17 ngrams, score: 0.783, lines: 5
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.44198
    [UNID] K.22815 — overlap: 17 ngrams, score: 0.524, lines: 3
           view: https://www.ebl.lmu.de/library/K.22815
    [UNID] K.20190 — overlap: 17 ngrams, score: 0.515, lines: 6
           desc: Late Babylonian legal or administrative. See K 18772.
           view: https://www.ebl.lmu.de/library/K.20190
    [UNID] K.20438 — overlap: 16 ngrams, score: 0.631, lines: 8
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20438
    [UNID] K.21194 — overlap: 15 ngrams, score: 0.717, lines: 4
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.21194
    [UNID] Sm.1422 — overlap: 14 ngrams, score: 0.625, lines: 5
           desc: Fragment of a clay tablet, few characters, Neo-Assyrian (?).
           view: https://www.ebl.lmu.de/library/Sm.1422
    ... and 37 more

------------------------------------------------------------------------
  GAP: Tablet II, lines ?–58 (4 lines)
------------------------------------------------------------------------
  Context before gap:
    [harimtu ana šâšū-ma izzakkara ana enk]īdu
    [ ... ni]šī
    [ ... mā]ti
    (EN: [drink the ale,  the destiny of the ]  land !’)
  >>> 4 LINE(S) MISSING <<<
  Context after gap:
    mūdû libbašū-ma ... [ ... ] ...
    [uttapp]iṣ barbarī-ma l[abbī uktašši]d
    [nīl]ūnim-ma nāqidū [rab]ûtu
    (EN: His heart [ now wise …])

  Candidate fragments by tablet (52 for Tablet II):

    [UNID] F.22 — overlap: 40 ngrams, score: 0.639, lines: 12
           view: https://www.ebl.lmu.de/library/F.22
    [UNID] K.13674 — overlap: 30 ngrams, score: 0.516, lines: 8
           desc: Fragment of a clay tablet, 6 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.13674
    [UNID] Sp.701 — overlap: 25 ngrams, score: 0.774, lines: 3
           view: https://www.ebl.lmu.de/library/Sp.701
    [UNID] K.18079 — overlap: 22 ngrams, score: 0.634, lines: 4
           desc: Listing of gods in sequence. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18079
    [UNID] K.20843 — overlap: 19 ngrams, score: 0.794, lines: 6
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20843
    [UNID] K.21742 — overlap: 19 ngrams, score: 0.514, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21742
    [UNID] K.14807 — overlap: 18 ngrams, score: 0.763, lines: 6
           desc: Fragment of a clay tablet; from left side. (?) explanatory l
           view: https://www.ebl.lmu.de/library/K.14807
    [UNID] BM.33654 — overlap: 18 ngrams, score: 0.556, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.33654
    [UNID] BM.82849 — overlap: 18 ngrams, score: 0.534, lines: 6
           desc: Clay tablet; fragment; school exercise with god list; Late B
           view: https://www.ebl.lmu.de/library/BM.82849
    [UNID] BM.44198 — overlap: 17 ngrams, score: 0.783, lines: 5
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.44198
    [UNID] K.22815 — overlap: 17 ngrams, score: 0.524, lines: 3
           view: https://www.ebl.lmu.de/library/K.22815
    [UNID] K.20190 — overlap: 17 ngrams, score: 0.515, lines: 6
           desc: Late Babylonian legal or administrative. See K 18772.
           view: https://www.ebl.lmu.de/library/K.20190
    [UNID] K.20438 — overlap: 16 ngrams, score: 0.631, lines: 8
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20438
    [UNID] K.21194 — overlap: 15 ngrams, score: 0.717, lines: 4
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.21194
    [UNID] Sm.1422 — overlap: 14 ngrams, score: 0.625, lines: 5
           desc: Fragment of a clay tablet, few characters, Neo-Assyrian (?).
           view: https://www.ebl.lmu.de/library/Sm.1422
    ... and 37 more

------------------------------------------------------------------------
  GAP: Tablet II, lines 65–66 (2 lines)
------------------------------------------------------------------------
  Context before gap:
    [en]kīdu nāqissunū-ma ē[ru amēlu]
    [ištēn eṭ]lu ana bīt emi? ... [ ... ]
    ina libbi uruk supūri ana ... [ ... ]
    (EN: [into] Uruk the sheepfold for … […])
  >>> 2 LINE(S) MISSING <<<
  Context after gap:
    šarru | [ša uruk | supūri? | ...]
    mutu? | [...]
    u [...]
    (EN: King [ of Uruk the sheepfold  ...])

  Candidate fragments by tablet (52 for Tablet II):

    [UNID] F.22 — overlap: 40 ngrams, score: 0.639, lines: 12
           view: https://www.ebl.lmu.de/library/F.22
    [UNID] K.13674 — overlap: 30 ngrams, score: 0.516, lines: 8
           desc: Fragment of a clay tablet, 6 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.13674
    [UNID] Sp.701 — overlap: 25 ngrams, score: 0.774, lines: 3
           view: https://www.ebl.lmu.de/library/Sp.701
    [UNID] K.18079 — overlap: 22 ngrams, score: 0.634, lines: 4
           desc: Listing of gods in sequence. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18079
    [UNID] K.20843 — overlap: 19 ngrams, score: 0.794, lines: 6
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20843
    [UNID] K.21742 — overlap: 19 ngrams, score: 0.514, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21742
    [UNID] K.14807 — overlap: 18 ngrams, score: 0.763, lines: 6
           desc: Fragment of a clay tablet; from left side. (?) explanatory l
           view: https://www.ebl.lmu.de/library/K.14807
    [UNID] BM.33654 — overlap: 18 ngrams, score: 0.556, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.33654
    [UNID] BM.82849 — overlap: 18 ngrams, score: 0.534, lines: 6
           desc: Clay tablet; fragment; school exercise with god list; Late B
           view: https://www.ebl.lmu.de/library/BM.82849
    [UNID] BM.44198 — overlap: 17 ngrams, score: 0.783, lines: 5
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.44198
    [UNID] K.22815 — overlap: 17 ngrams, score: 0.524, lines: 3
           view: https://www.ebl.lmu.de/library/K.22815
    [UNID] K.20190 — overlap: 17 ngrams, score: 0.515, lines: 6
           desc: Late Babylonian legal or administrative. See K 18772.
           view: https://www.ebl.lmu.de/library/K.20190
    [UNID] K.20438 — overlap: 16 ngrams, score: 0.631, lines: 8
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20438
    [UNID] K.21194 — overlap: 15 ngrams, score: 0.717, lines: 4
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.21194
    [UNID] Sm.1422 — overlap: 14 ngrams, score: 0.625, lines: 5
           desc: Fragment of a clay tablet, few characters, Neo-Assyrian (?).
           view: https://www.ebl.lmu.de/library/Sm.1422
    ... and 37 more

------------------------------------------------------------------------
  GAP: Tablet II, lines 4–99 (2 lines)
------------------------------------------------------------------------
  Context before gap:
    šarru | [ša uruk | supūri? | ...]
    mutu? | [...]
    u [...]
    (EN: And […])
  >>> 2 LINE(S) MISSING <<<
  Context after gap:
    [ittaziz-m]a ina sūqi ša uru[k supūri]
    [ ... ] ... ibēš dannūtī-ma [ ... ]
    iptaras alakta [ša gilgāmeš]
    (EN: [He stood] in the street of Uruk [the sheepfold.])

  Candidate fragments by tablet (52 for Tablet II):

    [UNID] F.22 — overlap: 40 ngrams, score: 0.639, lines: 12
           view: https://www.ebl.lmu.de/library/F.22
    [UNID] K.13674 — overlap: 30 ngrams, score: 0.516, lines: 8
           desc: Fragment of a clay tablet, 6 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.13674
    [UNID] Sp.701 — overlap: 25 ngrams, score: 0.774, lines: 3
           view: https://www.ebl.lmu.de/library/Sp.701
    [UNID] K.18079 — overlap: 22 ngrams, score: 0.634, lines: 4
           desc: Listing of gods in sequence. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18079
    [UNID] K.20843 — overlap: 19 ngrams, score: 0.794, lines: 6
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20843
    [UNID] K.21742 — overlap: 19 ngrams, score: 0.514, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21742
    [UNID] K.14807 — overlap: 18 ngrams, score: 0.763, lines: 6
           desc: Fragment of a clay tablet; from left side. (?) explanatory l
           view: https://www.ebl.lmu.de/library/K.14807
    [UNID] BM.33654 — overlap: 18 ngrams, score: 0.556, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.33654
    [UNID] BM.82849 — overlap: 18 ngrams, score: 0.534, lines: 6
           desc: Clay tablet; fragment; school exercise with god list; Late B
           view: https://www.ebl.lmu.de/library/BM.82849
    [UNID] BM.44198 — overlap: 17 ngrams, score: 0.783, lines: 5
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.44198
    [UNID] K.22815 — overlap: 17 ngrams, score: 0.524, lines: 3
           view: https://www.ebl.lmu.de/library/K.22815
    [UNID] K.20190 — overlap: 17 ngrams, score: 0.515, lines: 6
           desc: Late Babylonian legal or administrative. See K 18772.
           view: https://www.ebl.lmu.de/library/K.20190
    [UNID] K.20438 — overlap: 16 ngrams, score: 0.631, lines: 8
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20438
    [UNID] K.21194 — overlap: 15 ngrams, score: 0.717, lines: 4
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.21194
    [UNID] Sm.1422 — overlap: 14 ngrams, score: 0.625, lines: 5
           desc: Fragment of a clay tablet, few characters, Neo-Assyrian (?).
           view: https://www.ebl.lmu.de/library/Sm.1422
    ... and 37 more

------------------------------------------------------------------------
  GAP: Tablet II, lines 170–171 (2 lines)
------------------------------------------------------------------------
  Context before gap:
    rīmat-nin[sun pâša īpuš-ma iqabbi izakkarra ana gilgāmeš]
    mārī [ ... ] ... [ ... ]
    ṣarpiš ... [ ... ]
    (EN: bitterly you […])
  >>> 2 LINE(S) MISSING <<<
  Context after gap:
    ṣabtāta ... [ ... ]
    ... ina bābīšu [ ... ]
    ṣarpiš unamba? [ ... ]
    (EN: You hold […])

  Candidate fragments by tablet (52 for Tablet II):

    [UNID] F.22 — overlap: 40 ngrams, score: 0.639, lines: 12
           view: https://www.ebl.lmu.de/library/F.22
    [UNID] K.13674 — overlap: 30 ngrams, score: 0.516, lines: 8
           desc: Fragment of a clay tablet, 6 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.13674
    [UNID] Sp.701 — overlap: 25 ngrams, score: 0.774, lines: 3
           view: https://www.ebl.lmu.de/library/Sp.701
    [UNID] K.18079 — overlap: 22 ngrams, score: 0.634, lines: 4
           desc: Listing of gods in sequence. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18079
    [UNID] K.20843 — overlap: 19 ngrams, score: 0.794, lines: 6
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20843
    [UNID] K.21742 — overlap: 19 ngrams, score: 0.514, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21742
    [UNID] K.14807 — overlap: 18 ngrams, score: 0.763, lines: 6
           desc: Fragment of a clay tablet; from left side. (?) explanatory l
           view: https://www.ebl.lmu.de/library/K.14807
    [UNID] BM.33654 — overlap: 18 ngrams, score: 0.556, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.33654
    [UNID] BM.82849 — overlap: 18 ngrams, score: 0.534, lines: 6
           desc: Clay tablet; fragment; school exercise with god list; Late B
           view: https://www.ebl.lmu.de/library/BM.82849
    [UNID] BM.44198 — overlap: 17 ngrams, score: 0.783, lines: 5
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.44198
    [UNID] K.22815 — overlap: 17 ngrams, score: 0.524, lines: 3
           view: https://www.ebl.lmu.de/library/K.22815
    [UNID] K.20190 — overlap: 17 ngrams, score: 0.515, lines: 6
           desc: Late Babylonian legal or administrative. See K 18772.
           view: https://www.ebl.lmu.de/library/K.20190
    [UNID] K.20438 — overlap: 16 ngrams, score: 0.631, lines: 8
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20438
    [UNID] K.21194 — overlap: 15 ngrams, score: 0.717, lines: 4
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.21194
    [UNID] Sm.1422 — overlap: 14 ngrams, score: 0.625, lines: 5
           desc: Fragment of a clay tablet, few characters, Neo-Assyrian (?).
           view: https://www.ebl.lmu.de/library/Sm.1422
    ... and 37 more

------------------------------------------------------------------------
  GAP: Tablet II, line 192
------------------------------------------------------------------------
  Context before gap:
    [i]brī libbī uṣṣarripū ... [ ... ]
    ina dimmatim-ma iru[bbū ... ]
    [īr]ub adīru ana libbīya
    (EN: terror has entered my heart.)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    gilgāmeš pâšu! īpuš-ma iqabbi izak[kara ana enkīdu]
    [t]ušā-ma ibrī ana ... [ ... ]
    ... itkupu [ ... ]
    (EN: Gilgameš opened his mouth to speak, saying to Enkidu:)

  Candidate fragments by tablet (52 for Tablet II):

    [UNID] F.22 — overlap: 40 ngrams, score: 0.639, lines: 12
           view: https://www.ebl.lmu.de/library/F.22
    [UNID] K.13674 — overlap: 30 ngrams, score: 0.516, lines: 8
           desc: Fragment of a clay tablet, 6 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.13674
    [UNID] Sp.701 — overlap: 25 ngrams, score: 0.774, lines: 3
           view: https://www.ebl.lmu.de/library/Sp.701
    [UNID] K.18079 — overlap: 22 ngrams, score: 0.634, lines: 4
           desc: Listing of gods in sequence. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18079
    [UNID] K.20843 — overlap: 19 ngrams, score: 0.794, lines: 6
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20843
    [UNID] K.21742 — overlap: 19 ngrams, score: 0.514, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21742
    [UNID] K.14807 — overlap: 18 ngrams, score: 0.763, lines: 6
           desc: Fragment of a clay tablet; from left side. (?) explanatory l
           view: https://www.ebl.lmu.de/library/K.14807
    [UNID] BM.33654 — overlap: 18 ngrams, score: 0.556, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.33654
    [UNID] BM.82849 — overlap: 18 ngrams, score: 0.534, lines: 6
           desc: Clay tablet; fragment; school exercise with god list; Late B
           view: https://www.ebl.lmu.de/library/BM.82849
    [UNID] BM.44198 — overlap: 17 ngrams, score: 0.783, lines: 5
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.44198
    [UNID] K.22815 — overlap: 17 ngrams, score: 0.524, lines: 3
           view: https://www.ebl.lmu.de/library/K.22815
    [UNID] K.20190 — overlap: 17 ngrams, score: 0.515, lines: 6
           desc: Late Babylonian legal or administrative. See K 18772.
           view: https://www.ebl.lmu.de/library/K.20190
    [UNID] K.20438 — overlap: 16 ngrams, score: 0.631, lines: 8
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20438
    [UNID] K.21194 — overlap: 15 ngrams, score: 0.717, lines: 4
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.21194
    [UNID] Sm.1422 — overlap: 14 ngrams, score: 0.625, lines: 5
           desc: Fragment of a clay tablet, few characters, Neo-Assyrian (?).
           view: https://www.ebl.lmu.de/library/Sm.1422
    ... and 37 more

------------------------------------------------------------------------
  GAP: Tablet II, lines 202–212 (2 lines)
------------------------------------------------------------------------
  Context before gap:
    inannā-ma ibrī ... [ ... ]
    [ ... ] ... ina māti ... [ ... ]
    [ ... ] ... humbāb[a ... ]
    (EN: […] … Ḫubaba […])
  >>> 2 LINE(S) MISSING <<<
  Context after gap:
    luk[kis? ... ]
    lišbirā [ ... ]
    ašamšât[u ... ]
    (EN: let [ me cut  …])

  Candidate fragments by tablet (52 for Tablet II):

    [UNID] F.22 — overlap: 40 ngrams, score: 0.639, lines: 12
           view: https://www.ebl.lmu.de/library/F.22
    [UNID] K.13674 — overlap: 30 ngrams, score: 0.516, lines: 8
           desc: Fragment of a clay tablet, 6 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.13674
    [UNID] Sp.701 — overlap: 25 ngrams, score: 0.774, lines: 3
           view: https://www.ebl.lmu.de/library/Sp.701
    [UNID] K.18079 — overlap: 22 ngrams, score: 0.634, lines: 4
           desc: Listing of gods in sequence. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18079
    [UNID] K.20843 — overlap: 19 ngrams, score: 0.794, lines: 6
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20843
    [UNID] K.21742 — overlap: 19 ngrams, score: 0.514, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21742
    [UNID] K.14807 — overlap: 18 ngrams, score: 0.763, lines: 6
           desc: Fragment of a clay tablet; from left side. (?) explanatory l
           view: https://www.ebl.lmu.de/library/K.14807
    [UNID] BM.33654 — overlap: 18 ngrams, score: 0.556, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.33654
    [UNID] BM.82849 — overlap: 18 ngrams, score: 0.534, lines: 6
           desc: Clay tablet; fragment; school exercise with god list; Late B
           view: https://www.ebl.lmu.de/library/BM.82849
    [UNID] BM.44198 — overlap: 17 ngrams, score: 0.783, lines: 5
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.44198
    [UNID] K.22815 — overlap: 17 ngrams, score: 0.524, lines: 3
           view: https://www.ebl.lmu.de/library/K.22815
    [UNID] K.20190 — overlap: 17 ngrams, score: 0.515, lines: 6
           desc: Late Babylonian legal or administrative. See K 18772.
           view: https://www.ebl.lmu.de/library/K.20190
    [UNID] K.20438 — overlap: 16 ngrams, score: 0.631, lines: 8
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20438
    [UNID] K.21194 — overlap: 15 ngrams, score: 0.717, lines: 4
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.21194
    [UNID] Sm.1422 — overlap: 14 ngrams, score: 0.625, lines: 5
           desc: Fragment of a clay tablet, few characters, Neo-Assyrian (?).
           view: https://www.ebl.lmu.de/library/Sm.1422
    ... and 37 more

------------------------------------------------------------------------
  GAP: Tablet II, line 243
------------------------------------------------------------------------
  Context before gap:
    mūdû libbaka tuqu[nta amir?]
    alka ibrī ana kiškat[tî lumūha?]
    [ana ki]škattî [imūhū? ... ]
    (EN: [To the] forge [ they went , …])
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    [ašb]ū uštanaddanū ana [ ... ]
    haṣṣinnī niptiqu [ ... ]
    pāšī sebe bilā ... [ ... ]
    (EN: They [were sitting] down exchanging views, to […])

  Candidate fragments by tablet (52 for Tablet II):

    [UNID] F.22 — overlap: 40 ngrams, score: 0.639, lines: 12
           view: https://www.ebl.lmu.de/library/F.22
    [UNID] K.13674 — overlap: 30 ngrams, score: 0.516, lines: 8
           desc: Fragment of a clay tablet, 6 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.13674
    [UNID] Sp.701 — overlap: 25 ngrams, score: 0.774, lines: 3
           view: https://www.ebl.lmu.de/library/Sp.701
    [UNID] K.18079 — overlap: 22 ngrams, score: 0.634, lines: 4
           desc: Listing of gods in sequence. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18079
    [UNID] K.20843 — overlap: 19 ngrams, score: 0.794, lines: 6
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20843
    [UNID] K.21742 — overlap: 19 ngrams, score: 0.514, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21742
    [UNID] K.14807 — overlap: 18 ngrams, score: 0.763, lines: 6
           desc: Fragment of a clay tablet; from left side. (?) explanatory l
           view: https://www.ebl.lmu.de/library/K.14807
    [UNID] BM.33654 — overlap: 18 ngrams, score: 0.556, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.33654
    [UNID] BM.82849 — overlap: 18 ngrams, score: 0.534, lines: 6
           desc: Clay tablet; fragment; school exercise with god list; Late B
           view: https://www.ebl.lmu.de/library/BM.82849
    [UNID] BM.44198 — overlap: 17 ngrams, score: 0.783, lines: 5
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.44198
    [UNID] K.22815 — overlap: 17 ngrams, score: 0.524, lines: 3
           view: https://www.ebl.lmu.de/library/K.22815
    [UNID] K.20190 — overlap: 17 ngrams, score: 0.515, lines: 6
           desc: Late Babylonian legal or administrative. See K 18772.
           view: https://www.ebl.lmu.de/library/K.20190
    [UNID] K.20438 — overlap: 16 ngrams, score: 0.631, lines: 8
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20438
    [UNID] K.21194 — overlap: 15 ngrams, score: 0.717, lines: 4
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.21194
    [UNID] Sm.1422 — overlap: 14 ngrams, score: 0.625, lines: 5
           desc: Fragment of a clay tablet, few characters, Neo-Assyrian (?).
           view: https://www.ebl.lmu.de/library/Sm.1422
    ... and 37 more

------------------------------------------------------------------------
  GAP: Tablet II, line 251
------------------------------------------------------------------------
  Context before gap:
    haṣṣinnī niptiqu [ ... ]
    pāšī sebe bilā ... [ ... ]
    namṣārīšunu sebe bilā
    (EN: Their swords of seven talents each,)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    meserrīšunū ištêt bilā
    meserru ša [ ... ]
    ... [ ... ]
    (EN: Their belts of one talent apiece,)

  Candidate fragments by tablet (52 for Tablet II):

    [UNID] F.22 — overlap: 40 ngrams, score: 0.639, lines: 12
           view: https://www.ebl.lmu.de/library/F.22
    [UNID] K.13674 — overlap: 30 ngrams, score: 0.516, lines: 8
           desc: Fragment of a clay tablet, 6 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.13674
    [UNID] Sp.701 — overlap: 25 ngrams, score: 0.774, lines: 3
           view: https://www.ebl.lmu.de/library/Sp.701
    [UNID] K.18079 — overlap: 22 ngrams, score: 0.634, lines: 4
           desc: Listing of gods in sequence. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18079
    [UNID] K.20843 — overlap: 19 ngrams, score: 0.794, lines: 6
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20843
    [UNID] K.21742 — overlap: 19 ngrams, score: 0.514, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21742
    [UNID] K.14807 — overlap: 18 ngrams, score: 0.763, lines: 6
           desc: Fragment of a clay tablet; from left side. (?) explanatory l
           view: https://www.ebl.lmu.de/library/K.14807
    [UNID] BM.33654 — overlap: 18 ngrams, score: 0.556, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.33654
    [UNID] BM.82849 — overlap: 18 ngrams, score: 0.534, lines: 6
           desc: Clay tablet; fragment; school exercise with god list; Late B
           view: https://www.ebl.lmu.de/library/BM.82849
    [UNID] BM.44198 — overlap: 17 ngrams, score: 0.783, lines: 5
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.44198
    [UNID] K.22815 — overlap: 17 ngrams, score: 0.524, lines: 3
           view: https://www.ebl.lmu.de/library/K.22815
    [UNID] K.20190 — overlap: 17 ngrams, score: 0.515, lines: 6
           desc: Late Babylonian legal or administrative. See K 18772.
           view: https://www.ebl.lmu.de/library/K.20190
    [UNID] K.20438 — overlap: 16 ngrams, score: 0.631, lines: 8
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20438
    [UNID] K.21194 — overlap: 15 ngrams, score: 0.717, lines: 4
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.21194
    [UNID] Sm.1422 — overlap: 14 ngrams, score: 0.625, lines: 5
           desc: Fragment of a clay tablet, few characters, Neo-Assyrian (?).
           view: https://www.ebl.lmu.de/library/Sm.1422
    ... and 37 more

------------------------------------------------------------------------
  GAP: Tablet II, line 254
------------------------------------------------------------------------
  Context before gap:
    ... [ ... ]
    meserrīšunū ištêt bilā
    meserru ša [ ... ]
    (EN: the belt of […]’)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    šimâʾinni eṭlūtu <ša> <uruk> <supūri>
    eṭlūtu ša uruk mūdû [ ... ]
    agdapuš allak urha rū[qata ašar humbāba]
    (EN: ‘Listen to me, O young men (of Uruk the sheepfold!)  Scribal annotation:  five l)

  Candidate fragments by tablet (52 for Tablet II):

    [UNID] F.22 — overlap: 40 ngrams, score: 0.639, lines: 12
           view: https://www.ebl.lmu.de/library/F.22
    [UNID] K.13674 — overlap: 30 ngrams, score: 0.516, lines: 8
           desc: Fragment of a clay tablet, 6 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.13674
    [UNID] Sp.701 — overlap: 25 ngrams, score: 0.774, lines: 3
           view: https://www.ebl.lmu.de/library/Sp.701
    [UNID] K.18079 — overlap: 22 ngrams, score: 0.634, lines: 4
           desc: Listing of gods in sequence. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18079
    [UNID] K.20843 — overlap: 19 ngrams, score: 0.794, lines: 6
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20843
    [UNID] K.21742 — overlap: 19 ngrams, score: 0.514, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21742
    [UNID] K.14807 — overlap: 18 ngrams, score: 0.763, lines: 6
           desc: Fragment of a clay tablet; from left side. (?) explanatory l
           view: https://www.ebl.lmu.de/library/K.14807
    [UNID] BM.33654 — overlap: 18 ngrams, score: 0.556, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.33654
    [UNID] BM.82849 — overlap: 18 ngrams, score: 0.534, lines: 6
           desc: Clay tablet; fragment; school exercise with god list; Late B
           view: https://www.ebl.lmu.de/library/BM.82849
    [UNID] BM.44198 — overlap: 17 ngrams, score: 0.783, lines: 5
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.44198
    [UNID] K.22815 — overlap: 17 ngrams, score: 0.524, lines: 3
           view: https://www.ebl.lmu.de/library/K.22815
    [UNID] K.20190 — overlap: 17 ngrams, score: 0.515, lines: 6
           desc: Late Babylonian legal or administrative. See K 18772.
           view: https://www.ebl.lmu.de/library/K.20190
    [UNID] K.20438 — overlap: 16 ngrams, score: 0.631, lines: 8
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20438
    [UNID] K.21194 — overlap: 15 ngrams, score: 0.717, lines: 4
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.21194
    [UNID] Sm.1422 — overlap: 14 ngrams, score: 0.625, lines: 5
           desc: Fragment of a clay tablet, few characters, Neo-Assyrian (?).
           view: https://www.ebl.lmu.de/library/Sm.1422
    ... and 37 more

------------------------------------------------------------------------
  GAP: Tablet II, lines 302–322 (2 lines)
------------------------------------------------------------------------
  Context before gap:
    ana pulhāti ša nišī išīmšu ellil
    išmē-ma gilgāmeš amāt mālikī rabûti
    ippalis-m[a ... ] ... enkīdu
    (EN: he looked and … Enkidu.)
  >>> 2 LINE(S) MISSING <<<

  Candidate fragments by tablet (52 for Tablet II):

    [UNID] F.22 — overlap: 40 ngrams, score: 0.639, lines: 12
           view: https://www.ebl.lmu.de/library/F.22
    [UNID] K.13674 — overlap: 30 ngrams, score: 0.516, lines: 8
           desc: Fragment of a clay tablet, 6 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.13674
    [UNID] Sp.701 — overlap: 25 ngrams, score: 0.774, lines: 3
           view: https://www.ebl.lmu.de/library/Sp.701
    [UNID] K.18079 — overlap: 22 ngrams, score: 0.634, lines: 4
           desc: Listing of gods in sequence. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18079
    [UNID] K.20843 — overlap: 19 ngrams, score: 0.794, lines: 6
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20843
    [UNID] K.21742 — overlap: 19 ngrams, score: 0.514, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21742
    [UNID] K.14807 — overlap: 18 ngrams, score: 0.763, lines: 6
           desc: Fragment of a clay tablet; from left side. (?) explanatory l
           view: https://www.ebl.lmu.de/library/K.14807
    [UNID] BM.33654 — overlap: 18 ngrams, score: 0.556, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.33654
    [UNID] BM.82849 — overlap: 18 ngrams, score: 0.534, lines: 6
           desc: Clay tablet; fragment; school exercise with god list; Late B
           view: https://www.ebl.lmu.de/library/BM.82849
    [UNID] BM.44198 — overlap: 17 ngrams, score: 0.783, lines: 5
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.44198
    [UNID] K.22815 — overlap: 17 ngrams, score: 0.524, lines: 3
           view: https://www.ebl.lmu.de/library/K.22815
    [UNID] K.20190 — overlap: 17 ngrams, score: 0.515, lines: 6
           desc: Late Babylonian legal or administrative. See K 18772.
           view: https://www.ebl.lmu.de/library/K.20190
    [UNID] K.20438 — overlap: 16 ngrams, score: 0.631, lines: 8
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20438
    [UNID] K.21194 — overlap: 15 ngrams, score: 0.717, lines: 4
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.21194
    [UNID] Sm.1422 — overlap: 14 ngrams, score: 0.625, lines: 5
           desc: Fragment of a clay tablet, few characters, Neo-Assyrian (?).
           view: https://www.ebl.lmu.de/library/Sm.1422
    ... and 37 more

------------------------------------------------------------------------
  GAP: Tablet III, line 59
------------------------------------------------------------------------
  Context before gap:
    [š]ī ai īdurka ayya kallatu lihassiska
    [š]âšu ana maṣṣarāti ša mūši piqissu
    [ina barā]rīti [ ... ]
    (EN: At eventide […] …”)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    [ ... ] ... ana ...
    [ ... ] ...
    [ ... ] namāri
    (EN: […] to …,)

  Candidate fragments by tablet (117 for Tablet III):

    [UNID] BM.39420 — overlap: 41 ngrams, score: 0.503, lines: 12
           desc: Bilingual incantation.
           view: https://www.ebl.lmu.de/library/BM.39420
    [UNID] K.15548 — overlap: 29 ngrams, score: 0.527, lines: 12
           desc: Fragment of a clay tablet; omens. 8 + 3 lines of inscription
           view: https://www.ebl.lmu.de/library/K.15548
    [UNID] K.14756 — overlap: 27 ngrams, score: 0.527, lines: 5
           desc: Fragment of a clay tablet; from upper edge. list of gods, 4 
           view: https://www.ebl.lmu.de/library/K.14756
    [UNID] K.15012 — overlap: 24 ngrams, score: 0.523, lines: 11
           desc: Clay cylinder; historical inscription. 4 + 5 lines of inscri
           view: https://www.ebl.lmu.de/library/K.15012
    [UNID] BM.53390 — overlap: 23 ngrams, score: 0.550, lines: 4
           desc: Clay tablet; fragment; school exercise; Late Babylonian.
           view: https://www.ebl.lmu.de/library/BM.53390
    [UNID] K.22750 — overlap: 23 ngrams, score: 0.516, lines: 6
           view: https://www.ebl.lmu.de/library/K.22750
    [UNID] K.14243 — overlap: 19 ngrams, score: 0.560, lines: 6
           desc: Fragment of a clay tablet; bottom right corner. letter. (?) 
           view: https://www.ebl.lmu.de/library/K.14243
    [UNID] K.21361 — overlap: 18 ngrams, score: 0.793, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21361
    [UNID] BM.39218 — overlap: 18 ngrams, score: 0.506, lines: 10
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.39218
    [UNID] SU-1952.353 — overlap: 18 ngrams, score: 0.505, lines: 7
           view: https://www.ebl.lmu.de/library/SU-1952.353
    [UNID] K.17432 — overlap: 18 ngrams, score: 0.500, lines: 4
           desc: Omens. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17432
    [UNID] K.18641 — overlap: 17 ngrams, score: 0.699, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18641
    [UNID] K.22228 — overlap: 17 ngrams, score: 0.650, lines: 3
           desc: Fragment of a clay tablet.
           view: https://www.ebl.lmu.de/library/K.22228
    [UNID] K.21215 — overlap: 17 ngrams, score: 0.628, lines: 5
           desc: Literary/religious? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21215
    [UNID] K.17639 — overlap: 17 ngrams, score: 0.607, lines: 9
           desc: Ritual? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17639
    ... and 102 more

------------------------------------------------------------------------
  GAP: Tablet III, line 61
------------------------------------------------------------------------
  Context before gap:
    [ina barā]rīti [ ... ]
    [ ... ] ...
    [ ... ] ... ana ...
    (EN: […] to …,)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    [ ... ] namāri
    taptē-ma š[amaš? ... aṣ]ê ša būli
    ana ... [ ... ] tūṣâ ana māti
    (EN: … […] to shine.)

  Candidate fragments by tablet (117 for Tablet III):

    [UNID] BM.39420 — overlap: 41 ngrams, score: 0.503, lines: 12
           desc: Bilingual incantation.
           view: https://www.ebl.lmu.de/library/BM.39420
    [UNID] K.15548 — overlap: 29 ngrams, score: 0.527, lines: 12
           desc: Fragment of a clay tablet; omens. 8 + 3 lines of inscription
           view: https://www.ebl.lmu.de/library/K.15548
    [UNID] K.14756 — overlap: 27 ngrams, score: 0.527, lines: 5
           desc: Fragment of a clay tablet; from upper edge. list of gods, 4 
           view: https://www.ebl.lmu.de/library/K.14756
    [UNID] K.15012 — overlap: 24 ngrams, score: 0.523, lines: 11
           desc: Clay cylinder; historical inscription. 4 + 5 lines of inscri
           view: https://www.ebl.lmu.de/library/K.15012
    [UNID] BM.53390 — overlap: 23 ngrams, score: 0.550, lines: 4
           desc: Clay tablet; fragment; school exercise; Late Babylonian.
           view: https://www.ebl.lmu.de/library/BM.53390
    [UNID] K.22750 — overlap: 23 ngrams, score: 0.516, lines: 6
           view: https://www.ebl.lmu.de/library/K.22750
    [UNID] K.14243 — overlap: 19 ngrams, score: 0.560, lines: 6
           desc: Fragment of a clay tablet; bottom right corner. letter. (?) 
           view: https://www.ebl.lmu.de/library/K.14243
    [UNID] K.21361 — overlap: 18 ngrams, score: 0.793, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21361
    [UNID] BM.39218 — overlap: 18 ngrams, score: 0.506, lines: 10
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.39218
    [UNID] SU-1952.353 — overlap: 18 ngrams, score: 0.505, lines: 7
           view: https://www.ebl.lmu.de/library/SU-1952.353
    [UNID] K.17432 — overlap: 18 ngrams, score: 0.500, lines: 4
           desc: Omens. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17432
    [UNID] K.18641 — overlap: 17 ngrams, score: 0.699, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18641
    [UNID] K.22228 — overlap: 17 ngrams, score: 0.650, lines: 3
           desc: Fragment of a clay tablet.
           view: https://www.ebl.lmu.de/library/K.22228
    [UNID] K.21215 — overlap: 17 ngrams, score: 0.628, lines: 5
           desc: Literary/religious? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21215
    [UNID] K.17639 — overlap: 17 ngrams, score: 0.607, lines: 9
           desc: Ritual? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17639
    ... and 102 more

------------------------------------------------------------------------
  GAP: Tablet III, line 111
------------------------------------------------------------------------
  Context before gap:
    ai ... [ ... ] ai [ ... ] q[išti] e[rēni]
    [ ... ] ... ai ikš[ud ... ]
    [ ... ] ... ilūtīka r[abīti]
    (EN: […] your [great] divinity.’)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    [ ... ] ... kīma? [ ... ]
    [ ... ] ... kīma nišī-ma
    [ ... ] ... kīma <taq>bû
    (EN: […] …  like  […])

  Candidate fragments by tablet (117 for Tablet III):

    [UNID] BM.39420 — overlap: 41 ngrams, score: 0.503, lines: 12
           desc: Bilingual incantation.
           view: https://www.ebl.lmu.de/library/BM.39420
    [UNID] K.15548 — overlap: 29 ngrams, score: 0.527, lines: 12
           desc: Fragment of a clay tablet; omens. 8 + 3 lines of inscription
           view: https://www.ebl.lmu.de/library/K.15548
    [UNID] K.14756 — overlap: 27 ngrams, score: 0.527, lines: 5
           desc: Fragment of a clay tablet; from upper edge. list of gods, 4 
           view: https://www.ebl.lmu.de/library/K.14756
    [UNID] K.15012 — overlap: 24 ngrams, score: 0.523, lines: 11
           desc: Clay cylinder; historical inscription. 4 + 5 lines of inscri
           view: https://www.ebl.lmu.de/library/K.15012
    [UNID] BM.53390 — overlap: 23 ngrams, score: 0.550, lines: 4
           desc: Clay tablet; fragment; school exercise; Late Babylonian.
           view: https://www.ebl.lmu.de/library/BM.53390
    [UNID] K.22750 — overlap: 23 ngrams, score: 0.516, lines: 6
           view: https://www.ebl.lmu.de/library/K.22750
    [UNID] K.14243 — overlap: 19 ngrams, score: 0.560, lines: 6
           desc: Fragment of a clay tablet; bottom right corner. letter. (?) 
           view: https://www.ebl.lmu.de/library/K.14243
    [UNID] K.21361 — overlap: 18 ngrams, score: 0.793, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21361
    [UNID] BM.39218 — overlap: 18 ngrams, score: 0.506, lines: 10
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.39218
    [UNID] SU-1952.353 — overlap: 18 ngrams, score: 0.505, lines: 7
           view: https://www.ebl.lmu.de/library/SU-1952.353
    [UNID] K.17432 — overlap: 18 ngrams, score: 0.500, lines: 4
           desc: Omens. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17432
    [UNID] K.18641 — overlap: 17 ngrams, score: 0.699, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18641
    [UNID] K.22228 — overlap: 17 ngrams, score: 0.650, lines: 3
           desc: Fragment of a clay tablet.
           view: https://www.ebl.lmu.de/library/K.22228
    [UNID] K.21215 — overlap: 17 ngrams, score: 0.628, lines: 5
           desc: Literary/religious? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21215
    [UNID] K.17639 — overlap: 17 ngrams, score: 0.607, lines: 9
           desc: Ritual? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17639
    ... and 102 more

------------------------------------------------------------------------
  GAP: Tablet III, line 122
------------------------------------------------------------------------
  Context before gap:
    enkīdu issâm-ma išakkana ṭēma
    enkīdu dannu ul ṣīt ūrīya atta
    eninna atmūka itti šerkī ša gilgāmeš
    (EN: but now your brood (will be) with the oblates of Gilgameš,)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    ugbakkāti qašdāti u kulmašâti
    indī ittadi ana tikki enkīdu
    ugbakkātu ilqâ liqûta
    (EN: the priestesses, hierodules and temple girls.’)

  Candidate fragments by tablet (117 for Tablet III):

    [UNID] BM.39420 — overlap: 41 ngrams, score: 0.503, lines: 12
           desc: Bilingual incantation.
           view: https://www.ebl.lmu.de/library/BM.39420
    [UNID] K.15548 — overlap: 29 ngrams, score: 0.527, lines: 12
           desc: Fragment of a clay tablet; omens. 8 + 3 lines of inscription
           view: https://www.ebl.lmu.de/library/K.15548
    [UNID] K.14756 — overlap: 27 ngrams, score: 0.527, lines: 5
           desc: Fragment of a clay tablet; from upper edge. list of gods, 4 
           view: https://www.ebl.lmu.de/library/K.14756
    [UNID] K.15012 — overlap: 24 ngrams, score: 0.523, lines: 11
           desc: Clay cylinder; historical inscription. 4 + 5 lines of inscri
           view: https://www.ebl.lmu.de/library/K.15012
    [UNID] BM.53390 — overlap: 23 ngrams, score: 0.550, lines: 4
           desc: Clay tablet; fragment; school exercise; Late Babylonian.
           view: https://www.ebl.lmu.de/library/BM.53390
    [UNID] K.22750 — overlap: 23 ngrams, score: 0.516, lines: 6
           view: https://www.ebl.lmu.de/library/K.22750
    [UNID] K.14243 — overlap: 19 ngrams, score: 0.560, lines: 6
           desc: Fragment of a clay tablet; bottom right corner. letter. (?) 
           view: https://www.ebl.lmu.de/library/K.14243
    [UNID] K.21361 — overlap: 18 ngrams, score: 0.793, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21361
    [UNID] BM.39218 — overlap: 18 ngrams, score: 0.506, lines: 10
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.39218
    [UNID] SU-1952.353 — overlap: 18 ngrams, score: 0.505, lines: 7
           view: https://www.ebl.lmu.de/library/SU-1952.353
    [UNID] K.17432 — overlap: 18 ngrams, score: 0.500, lines: 4
           desc: Omens. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17432
    [UNID] K.18641 — overlap: 17 ngrams, score: 0.699, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18641
    [UNID] K.22228 — overlap: 17 ngrams, score: 0.650, lines: 3
           desc: Fragment of a clay tablet.
           view: https://www.ebl.lmu.de/library/K.22228
    [UNID] K.21215 — overlap: 17 ngrams, score: 0.628, lines: 5
           desc: Literary/religious? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21215
    [UNID] K.17639 — overlap: 17 ngrams, score: 0.607, lines: 9
           desc: Ritual? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17639
    ... and 102 more

------------------------------------------------------------------------
  GAP: Tablet III, lines 136–146 (2 lines)
------------------------------------------------------------------------
  Context before gap:
    [lū raksā qablāka lū ... pu]rīdaka
    [ina mūši šukun karāš nubat]ti
    [ ... li]ṣṣur
    (EN: [ by day may Shamash ] protect [ you ]!’)
  >>> 2 LINE(S) MISSING <<<
  Context after gap:
    [gi]lgāmeš ana [ ... ]
    ... [ ... ]
    [an]a abul erē[ni ... ]
    (EN: Gilgameš  to  […])

  Candidate fragments by tablet (117 for Tablet III):

    [UNID] BM.39420 — overlap: 41 ngrams, score: 0.503, lines: 12
           desc: Bilingual incantation.
           view: https://www.ebl.lmu.de/library/BM.39420
    [UNID] K.15548 — overlap: 29 ngrams, score: 0.527, lines: 12
           desc: Fragment of a clay tablet; omens. 8 + 3 lines of inscription
           view: https://www.ebl.lmu.de/library/K.15548
    [UNID] K.14756 — overlap: 27 ngrams, score: 0.527, lines: 5
           desc: Fragment of a clay tablet; from upper edge. list of gods, 4 
           view: https://www.ebl.lmu.de/library/K.14756
    [UNID] K.15012 — overlap: 24 ngrams, score: 0.523, lines: 11
           desc: Clay cylinder; historical inscription. 4 + 5 lines of inscri
           view: https://www.ebl.lmu.de/library/K.15012
    [UNID] BM.53390 — overlap: 23 ngrams, score: 0.550, lines: 4
           desc: Clay tablet; fragment; school exercise; Late Babylonian.
           view: https://www.ebl.lmu.de/library/BM.53390
    [UNID] K.22750 — overlap: 23 ngrams, score: 0.516, lines: 6
           view: https://www.ebl.lmu.de/library/K.22750
    [UNID] K.14243 — overlap: 19 ngrams, score: 0.560, lines: 6
           desc: Fragment of a clay tablet; bottom right corner. letter. (?) 
           view: https://www.ebl.lmu.de/library/K.14243
    [UNID] K.21361 — overlap: 18 ngrams, score: 0.793, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21361
    [UNID] BM.39218 — overlap: 18 ngrams, score: 0.506, lines: 10
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.39218
    [UNID] SU-1952.353 — overlap: 18 ngrams, score: 0.505, lines: 7
           view: https://www.ebl.lmu.de/library/SU-1952.353
    [UNID] K.17432 — overlap: 18 ngrams, score: 0.500, lines: 4
           desc: Omens. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17432
    [UNID] K.18641 — overlap: 17 ngrams, score: 0.699, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18641
    [UNID] K.22228 — overlap: 17 ngrams, score: 0.650, lines: 3
           desc: Fragment of a clay tablet.
           view: https://www.ebl.lmu.de/library/K.22228
    [UNID] K.21215 — overlap: 17 ngrams, score: 0.628, lines: 5
           desc: Literary/religious? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21215
    [UNID] K.17639 — overlap: 17 ngrams, score: 0.607, lines: 9
           desc: Ritual? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17639
    ... and 102 more

------------------------------------------------------------------------
  GAP: Tablet III, line 148
------------------------------------------------------------------------
  Context before gap:
    [ ... ] ...
    ... [ ... ]
    [gi]lgāmeš ana [ ... ]
    (EN: Gilgameš  to  […])
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    [an]a abul erē[ni ... ]
    [e]nkīdu ina bīt ... [ ... ]
    u gilgāmeš ina bīt ... [ ... ]
    (EN: [To] the Gate of Cedar […])

  Candidate fragments by tablet (117 for Tablet III):

    [UNID] BM.39420 — overlap: 41 ngrams, score: 0.503, lines: 12
           desc: Bilingual incantation.
           view: https://www.ebl.lmu.de/library/BM.39420
    [UNID] K.15548 — overlap: 29 ngrams, score: 0.527, lines: 12
           desc: Fragment of a clay tablet; omens. 8 + 3 lines of inscription
           view: https://www.ebl.lmu.de/library/K.15548
    [UNID] K.14756 — overlap: 27 ngrams, score: 0.527, lines: 5
           desc: Fragment of a clay tablet; from upper edge. list of gods, 4 
           view: https://www.ebl.lmu.de/library/K.14756
    [UNID] K.15012 — overlap: 24 ngrams, score: 0.523, lines: 11
           desc: Clay cylinder; historical inscription. 4 + 5 lines of inscri
           view: https://www.ebl.lmu.de/library/K.15012
    [UNID] BM.53390 — overlap: 23 ngrams, score: 0.550, lines: 4
           desc: Clay tablet; fragment; school exercise; Late Babylonian.
           view: https://www.ebl.lmu.de/library/BM.53390
    [UNID] K.22750 — overlap: 23 ngrams, score: 0.516, lines: 6
           view: https://www.ebl.lmu.de/library/K.22750
    [UNID] K.14243 — overlap: 19 ngrams, score: 0.560, lines: 6
           desc: Fragment of a clay tablet; bottom right corner. letter. (?) 
           view: https://www.ebl.lmu.de/library/K.14243
    [UNID] K.21361 — overlap: 18 ngrams, score: 0.793, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21361
    [UNID] BM.39218 — overlap: 18 ngrams, score: 0.506, lines: 10
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.39218
    [UNID] SU-1952.353 — overlap: 18 ngrams, score: 0.505, lines: 7
           view: https://www.ebl.lmu.de/library/SU-1952.353
    [UNID] K.17432 — overlap: 18 ngrams, score: 0.500, lines: 4
           desc: Omens. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17432
    [UNID] K.18641 — overlap: 17 ngrams, score: 0.699, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18641
    [UNID] K.22228 — overlap: 17 ngrams, score: 0.650, lines: 3
           desc: Fragment of a clay tablet.
           view: https://www.ebl.lmu.de/library/K.22228
    [UNID] K.21215 — overlap: 17 ngrams, score: 0.628, lines: 5
           desc: Literary/religious? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21215
    [UNID] K.17639 — overlap: 17 ngrams, score: 0.607, lines: 9
           desc: Ritual? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17639
    ... and 102 more

------------------------------------------------------------------------
  GAP: Tablet III, lines 155–159 (15 lines)
------------------------------------------------------------------------
  Context before gap:
    [bur]āšu surqinn[u ... ]
    [aš]bū? mārū ... [ ... ]
    [a]šar? ... [ ... ]
    (EN: where  … […])
  >>> 15 LINE(S) MISSING <<<
  Context after gap:
    [... | har]rāna
    [... | gilgām]eš
    [...] ...
    (EN: […] road)

  Candidate fragments by tablet (117 for Tablet III):

    [UNID] BM.39420 — overlap: 41 ngrams, score: 0.503, lines: 12
           desc: Bilingual incantation.
           view: https://www.ebl.lmu.de/library/BM.39420
    [UNID] K.15548 — overlap: 29 ngrams, score: 0.527, lines: 12
           desc: Fragment of a clay tablet; omens. 8 + 3 lines of inscription
           view: https://www.ebl.lmu.de/library/K.15548
    [UNID] K.14756 — overlap: 27 ngrams, score: 0.527, lines: 5
           desc: Fragment of a clay tablet; from upper edge. list of gods, 4 
           view: https://www.ebl.lmu.de/library/K.14756
    [UNID] K.15012 — overlap: 24 ngrams, score: 0.523, lines: 11
           desc: Clay cylinder; historical inscription. 4 + 5 lines of inscri
           view: https://www.ebl.lmu.de/library/K.15012
    [UNID] BM.53390 — overlap: 23 ngrams, score: 0.550, lines: 4
           desc: Clay tablet; fragment; school exercise; Late Babylonian.
           view: https://www.ebl.lmu.de/library/BM.53390
    [UNID] K.22750 — overlap: 23 ngrams, score: 0.516, lines: 6
           view: https://www.ebl.lmu.de/library/K.22750
    [UNID] K.14243 — overlap: 19 ngrams, score: 0.560, lines: 6
           desc: Fragment of a clay tablet; bottom right corner. letter. (?) 
           view: https://www.ebl.lmu.de/library/K.14243
    [UNID] K.21361 — overlap: 18 ngrams, score: 0.793, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21361
    [UNID] BM.39218 — overlap: 18 ngrams, score: 0.506, lines: 10
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.39218
    [UNID] SU-1952.353 — overlap: 18 ngrams, score: 0.505, lines: 7
           view: https://www.ebl.lmu.de/library/SU-1952.353
    [UNID] K.17432 — overlap: 18 ngrams, score: 0.500, lines: 4
           desc: Omens. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17432
    [UNID] K.18641 — overlap: 17 ngrams, score: 0.699, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18641
    [UNID] K.22228 — overlap: 17 ngrams, score: 0.650, lines: 3
           desc: Fragment of a clay tablet.
           view: https://www.ebl.lmu.de/library/K.22228
    [UNID] K.21215 — overlap: 17 ngrams, score: 0.628, lines: 5
           desc: Literary/religious? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21215
    [UNID] K.17639 — overlap: 17 ngrams, score: 0.607, lines: 9
           desc: Ritual? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17639
    ... and 102 more

------------------------------------------------------------------------
  GAP: Tablet III, lines 162–163 (2 lines)
------------------------------------------------------------------------
  Context before gap:
    [...] ...
    [... | har]rāna
    [... | gilgām]eš
    (EN: […] Gilgameš)
  >>> 2 LINE(S) MISSING <<<
  Context after gap:
    [...] | gilgāmeš
    [u kak]kū [ša gilgāmeš likšudū? humbāba]
    [ina ū]mīšū-ma š[amaš ana šahṭi? liškun? pānīšu?]
    (EN: […] Gilgameš)

  Candidate fragments by tablet (117 for Tablet III):

    [UNID] BM.39420 — overlap: 41 ngrams, score: 0.503, lines: 12
           desc: Bilingual incantation.
           view: https://www.ebl.lmu.de/library/BM.39420
    [UNID] K.15548 — overlap: 29 ngrams, score: 0.527, lines: 12
           desc: Fragment of a clay tablet; omens. 8 + 3 lines of inscription
           view: https://www.ebl.lmu.de/library/K.15548
    [UNID] K.14756 — overlap: 27 ngrams, score: 0.527, lines: 5
           desc: Fragment of a clay tablet; from upper edge. list of gods, 4 
           view: https://www.ebl.lmu.de/library/K.14756
    [UNID] K.15012 — overlap: 24 ngrams, score: 0.523, lines: 11
           desc: Clay cylinder; historical inscription. 4 + 5 lines of inscri
           view: https://www.ebl.lmu.de/library/K.15012
    [UNID] BM.53390 — overlap: 23 ngrams, score: 0.550, lines: 4
           desc: Clay tablet; fragment; school exercise; Late Babylonian.
           view: https://www.ebl.lmu.de/library/BM.53390
    [UNID] K.22750 — overlap: 23 ngrams, score: 0.516, lines: 6
           view: https://www.ebl.lmu.de/library/K.22750
    [UNID] K.14243 — overlap: 19 ngrams, score: 0.560, lines: 6
           desc: Fragment of a clay tablet; bottom right corner. letter. (?) 
           view: https://www.ebl.lmu.de/library/K.14243
    [UNID] K.21361 — overlap: 18 ngrams, score: 0.793, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21361
    [UNID] BM.39218 — overlap: 18 ngrams, score: 0.506, lines: 10
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.39218
    [UNID] SU-1952.353 — overlap: 18 ngrams, score: 0.505, lines: 7
           view: https://www.ebl.lmu.de/library/SU-1952.353
    [UNID] K.17432 — overlap: 18 ngrams, score: 0.500, lines: 4
           desc: Omens. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17432
    [UNID] K.18641 — overlap: 17 ngrams, score: 0.699, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18641
    [UNID] K.22228 — overlap: 17 ngrams, score: 0.650, lines: 3
           desc: Fragment of a clay tablet.
           view: https://www.ebl.lmu.de/library/K.22228
    [UNID] K.21215 — overlap: 17 ngrams, score: 0.628, lines: 5
           desc: Literary/religious? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21215
    [UNID] K.17639 — overlap: 17 ngrams, score: 0.607, lines: 9
           desc: Ritual? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17639
    ... and 102 more

------------------------------------------------------------------------
  GAP: Tablet III, lines 232–244 (3 lines)
------------------------------------------------------------------------
  Context before gap:
    izakkar [ana gilgāmeš]
    ibrī suhh[ir? ... ]
    gerra lā ... [ ... ]
    (EN: a journey not for […])
  >>> 3 LINE(S) MISSING <<<

  Candidate fragments by tablet (117 for Tablet III):

    [UNID] BM.39420 — overlap: 41 ngrams, score: 0.503, lines: 12
           desc: Bilingual incantation.
           view: https://www.ebl.lmu.de/library/BM.39420
    [UNID] K.15548 — overlap: 29 ngrams, score: 0.527, lines: 12
           desc: Fragment of a clay tablet; omens. 8 + 3 lines of inscription
           view: https://www.ebl.lmu.de/library/K.15548
    [UNID] K.14756 — overlap: 27 ngrams, score: 0.527, lines: 5
           desc: Fragment of a clay tablet; from upper edge. list of gods, 4 
           view: https://www.ebl.lmu.de/library/K.14756
    [UNID] K.15012 — overlap: 24 ngrams, score: 0.523, lines: 11
           desc: Clay cylinder; historical inscription. 4 + 5 lines of inscri
           view: https://www.ebl.lmu.de/library/K.15012
    [UNID] BM.53390 — overlap: 23 ngrams, score: 0.550, lines: 4
           desc: Clay tablet; fragment; school exercise; Late Babylonian.
           view: https://www.ebl.lmu.de/library/BM.53390
    [UNID] K.22750 — overlap: 23 ngrams, score: 0.516, lines: 6
           view: https://www.ebl.lmu.de/library/K.22750
    [UNID] K.14243 — overlap: 19 ngrams, score: 0.560, lines: 6
           desc: Fragment of a clay tablet; bottom right corner. letter. (?) 
           view: https://www.ebl.lmu.de/library/K.14243
    [UNID] K.21361 — overlap: 18 ngrams, score: 0.793, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21361
    [UNID] BM.39218 — overlap: 18 ngrams, score: 0.506, lines: 10
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.39218
    [UNID] SU-1952.353 — overlap: 18 ngrams, score: 0.505, lines: 7
           view: https://www.ebl.lmu.de/library/SU-1952.353
    [UNID] K.17432 — overlap: 18 ngrams, score: 0.500, lines: 4
           desc: Omens. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17432
    [UNID] K.18641 — overlap: 17 ngrams, score: 0.699, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18641
    [UNID] K.22228 — overlap: 17 ngrams, score: 0.650, lines: 3
           desc: Fragment of a clay tablet.
           view: https://www.ebl.lmu.de/library/K.22228
    [UNID] K.21215 — overlap: 17 ngrams, score: 0.628, lines: 5
           desc: Literary/religious? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21215
    [UNID] K.17639 — overlap: 17 ngrams, score: 0.607, lines: 9
           desc: Ritual? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17639
    ... and 102 more

------------------------------------------------------------------------
  GAP: Tablet IV, line 69
------------------------------------------------------------------------
  Context before gap:
    [ul ilu ītiq ammīni hamû šīrūʾa]
    [ibrī ātamar šanīta šutta]
    [u šutta ša āmuru kalîš šāšât]
    (EN: [and the dream that I saw was completely confused.]’)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    [ ... h]umbāba
    [ ... ] ... ša kurû arākšu
    [ ... ] ... rapaš qatnu
    (EN: [… was] Ḫumbaba.)

  Candidate fragments by tablet (26 for Tablet IV):

    [UNID] K.18405 — overlap: 14 ngrams, score: 1.000, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18405
    [UNID] 1876,1117.2629 — overlap: 14 ngrams, score: 0.522, lines: 12
           view: https://www.ebl.lmu.de/library/1876,1117.2629
    [UNID] K.16537 — overlap: 13 ngrams, score: 0.759, lines: 3
           desc: Fragment of a clay tablet; letter. 3 lines of inscription, N
           view: https://www.ebl.lmu.de/library/K.16537
    [UNID] Sm.1967 — overlap: 13 ngrams, score: 0.667, lines: 6
           desc: Fragment of a clay tablet, few characters, Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/Sm.1967
    [UNID] BM.98672 — overlap: 13 ngrams, score: 0.576, lines: 4
           desc: Fragment of a clay tablet, 4 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/BM.98672
    [UNID] K.21183 — overlap: 10 ngrams, score: 0.769, lines: 3
           desc: Administrative? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21183
    [UNID] BM.43813 — overlap: 10 ngrams, score: 0.514, lines: 6
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.43813
    [UNID] K.20677 — overlap: 9 ngrams, score: 1.000, lines: 3
           desc: Marked, Rm. Fragment of inscribed vessel? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20677
    [UNID] K.19372 — overlap: 9 ngrams, score: 0.839, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19372
    [UNID] K.21480 — overlap: 9 ngrams, score: 0.700, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21480
    [UNID] K.19960 — overlap: 9 ngrams, score: 0.700, lines: 8
           desc: Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19960
    [UNID] K.21712 — overlap: 8 ngrams, score: 1.000, lines: 6
           desc: Library text. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21712
    [UNID] K.18401 — overlap: 8 ngrams, score: 1.000, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18401
    [UNID] K.23095 — overlap: 8 ngrams, score: 0.735, lines: 3
           view: https://www.ebl.lmu.de/library/K.23095
    [UNID] K.21500 — overlap: 8 ngrams, score: 0.564, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21500
    ... and 11 more

------------------------------------------------------------------------
  GAP: Tablet IV, line 75
------------------------------------------------------------------------
  Context before gap:
    [ ... ] ... rapaš qatnu
    [ ... ] humbāba kīma ṣehri? immi?
    [ ... ] ...elšu
    (EN: […] …  over him .’)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    [u ina ša šēri amāt šamši damiqta nimmar]
    [ana ešrā bēr iksupū kusāpa]
    [ana šalašā bēr iškunū nubatta]
    (EN: ‘[And in the morning we will see a favourable message from Šamaš.]’)

  Candidate fragments by tablet (26 for Tablet IV):

    [UNID] K.18405 — overlap: 14 ngrams, score: 1.000, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18405
    [UNID] 1876,1117.2629 — overlap: 14 ngrams, score: 0.522, lines: 12
           view: https://www.ebl.lmu.de/library/1876,1117.2629
    [UNID] K.16537 — overlap: 13 ngrams, score: 0.759, lines: 3
           desc: Fragment of a clay tablet; letter. 3 lines of inscription, N
           view: https://www.ebl.lmu.de/library/K.16537
    [UNID] Sm.1967 — overlap: 13 ngrams, score: 0.667, lines: 6
           desc: Fragment of a clay tablet, few characters, Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/Sm.1967
    [UNID] BM.98672 — overlap: 13 ngrams, score: 0.576, lines: 4
           desc: Fragment of a clay tablet, 4 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/BM.98672
    [UNID] K.21183 — overlap: 10 ngrams, score: 0.769, lines: 3
           desc: Administrative? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21183
    [UNID] BM.43813 — overlap: 10 ngrams, score: 0.514, lines: 6
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.43813
    [UNID] K.20677 — overlap: 9 ngrams, score: 1.000, lines: 3
           desc: Marked, Rm. Fragment of inscribed vessel? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20677
    [UNID] K.19372 — overlap: 9 ngrams, score: 0.839, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19372
    [UNID] K.21480 — overlap: 9 ngrams, score: 0.700, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21480
    [UNID] K.19960 — overlap: 9 ngrams, score: 0.700, lines: 8
           desc: Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19960
    [UNID] K.21712 — overlap: 8 ngrams, score: 1.000, lines: 6
           desc: Library text. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21712
    [UNID] K.18401 — overlap: 8 ngrams, score: 1.000, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18401
    [UNID] K.23095 — overlap: 8 ngrams, score: 0.735, lines: 3
           view: https://www.ebl.lmu.de/library/K.23095
    [UNID] K.21500 — overlap: 8 ngrams, score: 0.564, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21500
    ... and 11 more

------------------------------------------------------------------------
  GAP: Tablet IV, lines 1–2 (2 lines)
------------------------------------------------------------------------
  Context before gap:
    [taʾʾald]am-ma ina ṣēri mitluka nileʾʾi
    [išme zikir ibrīš]u enkīdu šuttašu ušamharšu izakkara ana gil[gāmeš]
    [ibrī damqat] šunatka bani ... [ ... ]
    (EN: ‘[My friend,] your dream is good, [ its message ] is lucky.’)
  >>> 2 LINE(S) MISSING <<<
  Context after gap:
    ana ešrā bēr i[ksupū kusāpa]
    ana šalašā bēr iš[kunū nubatta]
    hanšā bēr il[likū kal ūmu]
    (EN: At twenty leagues they [broke bread,])

  Candidate fragments by tablet (26 for Tablet IV):

    [UNID] K.18405 — overlap: 14 ngrams, score: 1.000, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18405
    [UNID] 1876,1117.2629 — overlap: 14 ngrams, score: 0.522, lines: 12
           view: https://www.ebl.lmu.de/library/1876,1117.2629
    [UNID] K.16537 — overlap: 13 ngrams, score: 0.759, lines: 3
           desc: Fragment of a clay tablet; letter. 3 lines of inscription, N
           view: https://www.ebl.lmu.de/library/K.16537
    [UNID] Sm.1967 — overlap: 13 ngrams, score: 0.667, lines: 6
           desc: Fragment of a clay tablet, few characters, Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/Sm.1967
    [UNID] BM.98672 — overlap: 13 ngrams, score: 0.576, lines: 4
           desc: Fragment of a clay tablet, 4 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/BM.98672
    [UNID] K.21183 — overlap: 10 ngrams, score: 0.769, lines: 3
           desc: Administrative? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21183
    [UNID] BM.43813 — overlap: 10 ngrams, score: 0.514, lines: 6
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.43813
    [UNID] K.20677 — overlap: 9 ngrams, score: 1.000, lines: 3
           desc: Marked, Rm. Fragment of inscribed vessel? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20677
    [UNID] K.19372 — overlap: 9 ngrams, score: 0.839, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19372
    [UNID] K.21480 — overlap: 9 ngrams, score: 0.700, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21480
    [UNID] K.19960 — overlap: 9 ngrams, score: 0.700, lines: 8
           desc: Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19960
    [UNID] K.21712 — overlap: 8 ngrams, score: 1.000, lines: 6
           desc: Library text. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21712
    [UNID] K.18401 — overlap: 8 ngrams, score: 1.000, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18401
    [UNID] K.23095 — overlap: 8 ngrams, score: 0.735, lines: 3
           view: https://www.ebl.lmu.de/library/K.23095
    [UNID] K.21500 — overlap: 8 ngrams, score: 0.564, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21500
    ... and 11 more

------------------------------------------------------------------------
  GAP: Tablet IV, lines 7–9 (3 lines)
------------------------------------------------------------------------
  Context before gap:
    ana šalašā bēr iš[kunū nubatta]
    hanšā bēr il[likū kal ūmu]
    ašar ... [ ... ]
    (EN: Where … […])
  >>> 3 LINE(S) MISSING <<<
  Context after gap:
    [ana ešrā b]ēr i[ksupū kusāpa]
    [ana šal]ašā bēr iškunū [nubatta]
    [ha]nšā bēr ill[ikū kal ūmi]
    (EN: [At twenty] leagues they [broke bread,])

  Candidate fragments by tablet (26 for Tablet IV):

    [UNID] K.18405 — overlap: 14 ngrams, score: 1.000, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18405
    [UNID] 1876,1117.2629 — overlap: 14 ngrams, score: 0.522, lines: 12
           view: https://www.ebl.lmu.de/library/1876,1117.2629
    [UNID] K.16537 — overlap: 13 ngrams, score: 0.759, lines: 3
           desc: Fragment of a clay tablet; letter. 3 lines of inscription, N
           view: https://www.ebl.lmu.de/library/K.16537
    [UNID] Sm.1967 — overlap: 13 ngrams, score: 0.667, lines: 6
           desc: Fragment of a clay tablet, few characters, Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/Sm.1967
    [UNID] BM.98672 — overlap: 13 ngrams, score: 0.576, lines: 4
           desc: Fragment of a clay tablet, 4 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/BM.98672
    [UNID] K.21183 — overlap: 10 ngrams, score: 0.769, lines: 3
           desc: Administrative? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21183
    [UNID] BM.43813 — overlap: 10 ngrams, score: 0.514, lines: 6
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.43813
    [UNID] K.20677 — overlap: 9 ngrams, score: 1.000, lines: 3
           desc: Marked, Rm. Fragment of inscribed vessel? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20677
    [UNID] K.19372 — overlap: 9 ngrams, score: 0.839, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19372
    [UNID] K.21480 — overlap: 9 ngrams, score: 0.700, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21480
    [UNID] K.19960 — overlap: 9 ngrams, score: 0.700, lines: 8
           desc: Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19960
    [UNID] K.21712 — overlap: 8 ngrams, score: 1.000, lines: 6
           desc: Library text. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21712
    [UNID] K.18401 — overlap: 8 ngrams, score: 1.000, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18401
    [UNID] K.23095 — overlap: 8 ngrams, score: 0.735, lines: 3
           view: https://www.ebl.lmu.de/library/K.23095
    [UNID] K.21500 — overlap: 8 ngrams, score: 0.564, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21500
    ... and 11 more

------------------------------------------------------------------------
  GAP: Tablet IV, line 160
------------------------------------------------------------------------
  Context before gap:
    [ ... ] humbāba kīma ... [ ... ]
    [ ... in]appahū [ ... ] elī[šu]
    [ ... ] ... nišakka[n nuka]ssâ idīšu
    (EN: We shall bring about his [ defeat , we shall] bind his arms,)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    [ ... ] ... nizzazza eli [ṣēr]īšu
    [u ina ša] šēri amāt šamši damiqta ni[mmar]
    [ana] ešrā bēr iksupū kusāpa
    (EN: His […,] we shall stand there upon [him.])

  Candidate fragments by tablet (26 for Tablet IV):

    [UNID] K.18405 — overlap: 14 ngrams, score: 1.000, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18405
    [UNID] 1876,1117.2629 — overlap: 14 ngrams, score: 0.522, lines: 12
           view: https://www.ebl.lmu.de/library/1876,1117.2629
    [UNID] K.16537 — overlap: 13 ngrams, score: 0.759, lines: 3
           desc: Fragment of a clay tablet; letter. 3 lines of inscription, N
           view: https://www.ebl.lmu.de/library/K.16537
    [UNID] Sm.1967 — overlap: 13 ngrams, score: 0.667, lines: 6
           desc: Fragment of a clay tablet, few characters, Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/Sm.1967
    [UNID] BM.98672 — overlap: 13 ngrams, score: 0.576, lines: 4
           desc: Fragment of a clay tablet, 4 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/BM.98672
    [UNID] K.21183 — overlap: 10 ngrams, score: 0.769, lines: 3
           desc: Administrative? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21183
    [UNID] BM.43813 — overlap: 10 ngrams, score: 0.514, lines: 6
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.43813
    [UNID] K.20677 — overlap: 9 ngrams, score: 1.000, lines: 3
           desc: Marked, Rm. Fragment of inscribed vessel? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20677
    [UNID] K.19372 — overlap: 9 ngrams, score: 0.839, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19372
    [UNID] K.21480 — overlap: 9 ngrams, score: 0.700, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21480
    [UNID] K.19960 — overlap: 9 ngrams, score: 0.700, lines: 8
           desc: Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19960
    [UNID] K.21712 — overlap: 8 ngrams, score: 1.000, lines: 6
           desc: Library text. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21712
    [UNID] K.18401 — overlap: 8 ngrams, score: 1.000, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18401
    [UNID] K.23095 — overlap: 8 ngrams, score: 0.735, lines: 3
           view: https://www.ebl.lmu.de/library/K.23095
    [UNID] K.21500 — overlap: 8 ngrams, score: 0.564, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21500
    ... and 11 more

------------------------------------------------------------------------
  GAP: Tablet IV, line 1
------------------------------------------------------------------------
  Context before gap:
    [ul ilu ītiq ammīni hamû šīrūʾa]
    [ibrī ātamar hamušta šutta]
    [u šutta ša āmuru kalîš šāšât]
    (EN: [and the dream that I saw was completely confused.]’)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    ša pîšu [ ... ]
    eṭla ša tāmuru [ ... ]
    ina ūmīšū-ma [ ... ]
    (EN: ‘The one whose mouth […])

  Candidate fragments by tablet (26 for Tablet IV):

    [UNID] K.18405 — overlap: 14 ngrams, score: 1.000, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18405
    [UNID] 1876,1117.2629 — overlap: 14 ngrams, score: 0.522, lines: 12
           view: https://www.ebl.lmu.de/library/1876,1117.2629
    [UNID] K.16537 — overlap: 13 ngrams, score: 0.759, lines: 3
           desc: Fragment of a clay tablet; letter. 3 lines of inscription, N
           view: https://www.ebl.lmu.de/library/K.16537
    [UNID] Sm.1967 — overlap: 13 ngrams, score: 0.667, lines: 6
           desc: Fragment of a clay tablet, few characters, Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/Sm.1967
    [UNID] BM.98672 — overlap: 13 ngrams, score: 0.576, lines: 4
           desc: Fragment of a clay tablet, 4 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/BM.98672
    [UNID] K.21183 — overlap: 10 ngrams, score: 0.769, lines: 3
           desc: Administrative? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21183
    [UNID] BM.43813 — overlap: 10 ngrams, score: 0.514, lines: 6
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.43813
    [UNID] K.20677 — overlap: 9 ngrams, score: 1.000, lines: 3
           desc: Marked, Rm. Fragment of inscribed vessel? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20677
    [UNID] K.19372 — overlap: 9 ngrams, score: 0.839, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19372
    [UNID] K.21480 — overlap: 9 ngrams, score: 0.700, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21480
    [UNID] K.19960 — overlap: 9 ngrams, score: 0.700, lines: 8
           desc: Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19960
    [UNID] K.21712 — overlap: 8 ngrams, score: 1.000, lines: 6
           desc: Library text. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21712
    [UNID] K.18401 — overlap: 8 ngrams, score: 1.000, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18401
    [UNID] K.23095 — overlap: 8 ngrams, score: 0.735, lines: 3
           view: https://www.ebl.lmu.de/library/K.23095
    [UNID] K.21500 — overlap: 8 ngrams, score: 0.564, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21500
    ... and 11 more

------------------------------------------------------------------------
  GAP: Tablet IV, line 1
------------------------------------------------------------------------
  Context before gap:
    gilgāmeš pâšu īp[uš-ma iqabbi izakkara ana enkīdu]
    [i]brī lun[īr? ... ]
    [ ... ] an[a ... ]
    (EN: […] to […’])
  >>> 3 LINE(S) MISSING <<<

  Candidate fragments by tablet (26 for Tablet IV):

    [UNID] K.18405 — overlap: 14 ngrams, score: 1.000, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18405
    [UNID] 1876,1117.2629 — overlap: 14 ngrams, score: 0.522, lines: 12
           view: https://www.ebl.lmu.de/library/1876,1117.2629
    [UNID] K.16537 — overlap: 13 ngrams, score: 0.759, lines: 3
           desc: Fragment of a clay tablet; letter. 3 lines of inscription, N
           view: https://www.ebl.lmu.de/library/K.16537
    [UNID] Sm.1967 — overlap: 13 ngrams, score: 0.667, lines: 6
           desc: Fragment of a clay tablet, few characters, Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/Sm.1967
    [UNID] BM.98672 — overlap: 13 ngrams, score: 0.576, lines: 4
           desc: Fragment of a clay tablet, 4 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/BM.98672
    [UNID] K.21183 — overlap: 10 ngrams, score: 0.769, lines: 3
           desc: Administrative? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21183
    [UNID] BM.43813 — overlap: 10 ngrams, score: 0.514, lines: 6
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.43813
    [UNID] K.20677 — overlap: 9 ngrams, score: 1.000, lines: 3
           desc: Marked, Rm. Fragment of inscribed vessel? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20677
    [UNID] K.19372 — overlap: 9 ngrams, score: 0.839, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19372
    [UNID] K.21480 — overlap: 9 ngrams, score: 0.700, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21480
    [UNID] K.19960 — overlap: 9 ngrams, score: 0.700, lines: 8
           desc: Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19960
    [UNID] K.21712 — overlap: 8 ngrams, score: 1.000, lines: 6
           desc: Library text. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21712
    [UNID] K.18401 — overlap: 8 ngrams, score: 1.000, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18401
    [UNID] K.23095 — overlap: 8 ngrams, score: 0.735, lines: 3
           view: https://www.ebl.lmu.de/library/K.23095
    [UNID] K.21500 — overlap: 8 ngrams, score: 0.564, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21500
    ... and 11 more

------------------------------------------------------------------------
  GAP: Tablet V, line 54
------------------------------------------------------------------------
  Context before gap:
    [ ... ] rēqi ikšudū kilallān
    [ugammir]ū amâtīšunu šunu izzizzū
    [izzizzū]-ma inappatū qiš[ta]
    (EN: They stood  marvelling  at the forest,)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    i[š]tu ullânum-ma namṣārī ... [ ... ]
    u ištu tākalāti [ ... ]
    ha[ṣṣi]nnū litputū [ ... ]
    (EN: At once the swords…,)

  Candidate fragments by tablet (78 for Tablet V):

    [UNID] K.19450 — overlap: 41 ngrams, score: 0.504, lines: 6
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19450
    [UNID] BM.36139 — overlap: 32 ngrams, score: 0.585, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.36139
    [UNID] K.17731 — overlap: 26 ngrams, score: 0.557, lines: 6
           desc: tuquntu. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17731
    [UNID] K.21568 — overlap: 25 ngrams, score: 0.509, lines: 5
           desc: List of Akkadian words. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21568
    [UNID] Rm-II.486 — overlap: 24 ngrams, score: 0.610, lines: 6
           desc: Fragment of a clay cylinder, 5 lines of inscription, Neo-Ass
           view: https://www.ebl.lmu.de/library/Rm-II.486
    [UNID] K.15875 — overlap: 24 ngrams, score: 0.548, lines: 2
           desc: Fragment of a clay tablet; from lower half of reverse. colop
           view: https://www.ebl.lmu.de/library/K.15875
    [UNID] 2023,6003.723 — overlap: 21 ngrams, score: 0.559, lines: 8
           view: https://www.ebl.lmu.de/library/2023,6003.723
    [UNID] K.17580 — overlap: 20 ngrams, score: 0.575, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17580
    [UNID] K.18820 — overlap: 19 ngrams, score: 0.728, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18820
    [UNID] K.22656 — overlap: 19 ngrams, score: 0.620, lines: 4
           view: https://www.ebl.lmu.de/library/K.22656
    [UNID] BM.41219 — overlap: 18 ngrams, score: 0.591, lines: 6
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.41219
    [UNID] K.19238 — overlap: 17 ngrams, score: 0.719, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19238
    [UNID] K.18789 — overlap: 17 ngrams, score: 0.667, lines: 5
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.18789
    [other] K.19040 — overlap: 17 ngrams, score: 0.638, lines: 7
           desc: Omens. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19040
    [UNID] 1880,0617.2600 — overlap: 17 ngrams, score: 0.552, lines: 7
           view: https://www.ebl.lmu.de/library/1880,0617.2600
    ... and 63 more

------------------------------------------------------------------------
  GAP: Tablet V, line 105
------------------------------------------------------------------------
  Context before gap:
    kīma rīmi kadri itkup[u ... ]
    [i]ttilta issī-ma mali pi[ritta ( ... ) ]
    [m]aṣṣar qišāti išassi
    (EN: the guardian of the forests was bellowing,)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    humbāba kīma adad i[raggum]
    humbāba pâšu īpuš-ma iqabbi izakkara ana gilgām[eš]
    limtalkū lillū gilgāmeš nuʾû amēlu mīnâ tal[likam] adi mahrīya
    (EN: Ḫumbaba was [thundering] like the God of the Storm.)

  Candidate fragments by tablet (78 for Tablet V):

    [UNID] K.19450 — overlap: 41 ngrams, score: 0.504, lines: 6
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19450
    [UNID] BM.36139 — overlap: 32 ngrams, score: 0.585, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.36139
    [UNID] K.17731 — overlap: 26 ngrams, score: 0.557, lines: 6
           desc: tuquntu. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17731
    [UNID] K.21568 — overlap: 25 ngrams, score: 0.509, lines: 5
           desc: List of Akkadian words. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21568
    [UNID] Rm-II.486 — overlap: 24 ngrams, score: 0.610, lines: 6
           desc: Fragment of a clay cylinder, 5 lines of inscription, Neo-Ass
           view: https://www.ebl.lmu.de/library/Rm-II.486
    [UNID] K.15875 — overlap: 24 ngrams, score: 0.548, lines: 2
           desc: Fragment of a clay tablet; from lower half of reverse. colop
           view: https://www.ebl.lmu.de/library/K.15875
    [UNID] 2023,6003.723 — overlap: 21 ngrams, score: 0.559, lines: 8
           view: https://www.ebl.lmu.de/library/2023,6003.723
    [UNID] K.17580 — overlap: 20 ngrams, score: 0.575, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17580
    [UNID] K.18820 — overlap: 19 ngrams, score: 0.728, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18820
    [UNID] K.22656 — overlap: 19 ngrams, score: 0.620, lines: 4
           view: https://www.ebl.lmu.de/library/K.22656
    [UNID] BM.41219 — overlap: 18 ngrams, score: 0.591, lines: 6
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.41219
    [UNID] K.19238 — overlap: 17 ngrams, score: 0.719, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19238
    [UNID] K.18789 — overlap: 17 ngrams, score: 0.667, lines: 5
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.18789
    [other] K.19040 — overlap: 17 ngrams, score: 0.638, lines: 7
           desc: Omens. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19040
    [UNID] 1880,0617.2600 — overlap: 17 ngrams, score: 0.552, lines: 7
           view: https://www.ebl.lmu.de/library/1880,0617.2600
    ... and 63 more

------------------------------------------------------------------------
  GAP: Tablet V, line 141
------------------------------------------------------------------------
  Context before gap:
    ai [ ... ]
    [...-k]a
    šūtu liṭṭu[l ... ]
    (EN: And as for him, let him look […])
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    [šu]nātu mala tātammaru ... [ ... ]
    [ ... ]
    [ ... ]
    (EN: keep in your thoughts all the dreams that you had!’)

  Candidate fragments by tablet (78 for Tablet V):

    [UNID] K.19450 — overlap: 41 ngrams, score: 0.504, lines: 6
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19450
    [UNID] BM.36139 — overlap: 32 ngrams, score: 0.585, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.36139
    [UNID] K.17731 — overlap: 26 ngrams, score: 0.557, lines: 6
           desc: tuquntu. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17731
    [UNID] K.21568 — overlap: 25 ngrams, score: 0.509, lines: 5
           desc: List of Akkadian words. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21568
    [UNID] Rm-II.486 — overlap: 24 ngrams, score: 0.610, lines: 6
           desc: Fragment of a clay cylinder, 5 lines of inscription, Neo-Ass
           view: https://www.ebl.lmu.de/library/Rm-II.486
    [UNID] K.15875 — overlap: 24 ngrams, score: 0.548, lines: 2
           desc: Fragment of a clay tablet; from lower half of reverse. colop
           view: https://www.ebl.lmu.de/library/K.15875
    [UNID] 2023,6003.723 — overlap: 21 ngrams, score: 0.559, lines: 8
           view: https://www.ebl.lmu.de/library/2023,6003.723
    [UNID] K.17580 — overlap: 20 ngrams, score: 0.575, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17580
    [UNID] K.18820 — overlap: 19 ngrams, score: 0.728, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18820
    [UNID] K.22656 — overlap: 19 ngrams, score: 0.620, lines: 4
           view: https://www.ebl.lmu.de/library/K.22656
    [UNID] BM.41219 — overlap: 18 ngrams, score: 0.591, lines: 6
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.41219
    [UNID] K.19238 — overlap: 17 ngrams, score: 0.719, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19238
    [UNID] K.18789 — overlap: 17 ngrams, score: 0.667, lines: 5
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.18789
    [other] K.19040 — overlap: 17 ngrams, score: 0.638, lines: 7
           desc: Omens. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19040
    [UNID] 1880,0617.2600 — overlap: 17 ngrams, score: 0.552, lines: 7
           view: https://www.ebl.lmu.de/library/1880,0617.2600
    ... and 63 more

------------------------------------------------------------------------
  GAP: Tablet V, lines 143–151 (9 lines)
------------------------------------------------------------------------
  Context before gap:
    šūtu liṭṭu[l ... ]
    [ ... ]
    [šu]nātu mala tātammaru ... [ ... ]
    (EN: keep in your thoughts all the dreams that you had!’)
  >>> 9 LINE(S) MISSING <<<
  Context after gap:
    [ ... ana ap]sî lū tardū
    iššīšunūtī-ma [šamû?] rūqū
    imhaṣ qaqqaram-ma pīlu uštamhiršu
    (EN: [I shall] smite the ground so they fall to the Ocean Below!’)

  Candidate fragments by tablet (78 for Tablet V):

    [UNID] K.19450 — overlap: 41 ngrams, score: 0.504, lines: 6
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19450
    [UNID] BM.36139 — overlap: 32 ngrams, score: 0.585, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.36139
    [UNID] K.17731 — overlap: 26 ngrams, score: 0.557, lines: 6
           desc: tuquntu. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17731
    [UNID] K.21568 — overlap: 25 ngrams, score: 0.509, lines: 5
           desc: List of Akkadian words. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21568
    [UNID] Rm-II.486 — overlap: 24 ngrams, score: 0.610, lines: 6
           desc: Fragment of a clay cylinder, 5 lines of inscription, Neo-Ass
           view: https://www.ebl.lmu.de/library/Rm-II.486
    [UNID] K.15875 — overlap: 24 ngrams, score: 0.548, lines: 2
           desc: Fragment of a clay tablet; from lower half of reverse. colop
           view: https://www.ebl.lmu.de/library/K.15875
    [UNID] 2023,6003.723 — overlap: 21 ngrams, score: 0.559, lines: 8
           view: https://www.ebl.lmu.de/library/2023,6003.723
    [UNID] K.17580 — overlap: 20 ngrams, score: 0.575, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17580
    [UNID] K.18820 — overlap: 19 ngrams, score: 0.728, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18820
    [UNID] K.22656 — overlap: 19 ngrams, score: 0.620, lines: 4
           view: https://www.ebl.lmu.de/library/K.22656
    [UNID] BM.41219 — overlap: 18 ngrams, score: 0.591, lines: 6
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.41219
    [UNID] K.19238 — overlap: 17 ngrams, score: 0.719, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19238
    [UNID] K.18789 — overlap: 17 ngrams, score: 0.667, lines: 5
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.18789
    [other] K.19040 — overlap: 17 ngrams, score: 0.638, lines: 7
           desc: Omens. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19040
    [UNID] 1880,0617.2600 — overlap: 17 ngrams, score: 0.552, lines: 7
           view: https://www.ebl.lmu.de/library/1880,0617.2600
    ... and 63 more

------------------------------------------------------------------------
  GAP: Tablet V, lines 183–184 (2 lines)
------------------------------------------------------------------------
  Context before gap:
    [ ... ] unninnūšu ... [ ... ]
    [ ... iramm]ī-ma [u]l [ ... ]
    [ ... ] a[n]a [ ... ]
    (EN: He will bind us fast in the Forest of Cedar,)
  >>> 2 LINE(S) MISSING <<<
  Context after gap:
    [išši rēšīšu humbāba ana pān šamaš ibakki]
    [ana pān šarūri ša šamaš illakā dimāšu]
    [ ... ]
    (EN: [Ḫumbaba lifted his head, weeping before Šamaš,])

  Candidate fragments by tablet (78 for Tablet V):

    [UNID] K.19450 — overlap: 41 ngrams, score: 0.504, lines: 6
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19450
    [UNID] BM.36139 — overlap: 32 ngrams, score: 0.585, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.36139
    [UNID] K.17731 — overlap: 26 ngrams, score: 0.557, lines: 6
           desc: tuquntu. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17731
    [UNID] K.21568 — overlap: 25 ngrams, score: 0.509, lines: 5
           desc: List of Akkadian words. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21568
    [UNID] Rm-II.486 — overlap: 24 ngrams, score: 0.610, lines: 6
           desc: Fragment of a clay cylinder, 5 lines of inscription, Neo-Ass
           view: https://www.ebl.lmu.de/library/Rm-II.486
    [UNID] K.15875 — overlap: 24 ngrams, score: 0.548, lines: 2
           desc: Fragment of a clay tablet; from lower half of reverse. colop
           view: https://www.ebl.lmu.de/library/K.15875
    [UNID] 2023,6003.723 — overlap: 21 ngrams, score: 0.559, lines: 8
           view: https://www.ebl.lmu.de/library/2023,6003.723
    [UNID] K.17580 — overlap: 20 ngrams, score: 0.575, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17580
    [UNID] K.18820 — overlap: 19 ngrams, score: 0.728, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18820
    [UNID] K.22656 — overlap: 19 ngrams, score: 0.620, lines: 4
           view: https://www.ebl.lmu.de/library/K.22656
    [UNID] BM.41219 — overlap: 18 ngrams, score: 0.591, lines: 6
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.41219
    [UNID] K.19238 — overlap: 17 ngrams, score: 0.719, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19238
    [UNID] K.18789 — overlap: 17 ngrams, score: 0.667, lines: 5
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.18789
    [other] K.19040 — overlap: 17 ngrams, score: 0.638, lines: 7
           desc: Omens. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19040
    [UNID] 1880,0617.2600 — overlap: 17 ngrams, score: 0.552, lines: 7
           view: https://www.ebl.lmu.de/library/1880,0617.2600
    ... and 63 more

------------------------------------------------------------------------
  GAP: Tablet V, line 187
------------------------------------------------------------------------
  Context before gap:
    [ ... ]
    [išši rēšīšu humbāba ana pān šamaš ibakki]
    [ana pān šarūri ša šamaš illakā dimāšu]
    (EN: [his tears flowing under the rays of the sun:])
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    amrātā-ma ṭēmī qištīya ṭēmī ... [ ( ... ) ]
    u tīde kalīšunu ša qabê
    lū aššīka lū ālulka ina nēreb papalli qištīya
    (EN: ‘You are experienced in the ways of my forest, the ways […,])

  Candidate fragments by tablet (78 for Tablet V):

    [UNID] K.19450 — overlap: 41 ngrams, score: 0.504, lines: 6
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19450
    [UNID] BM.36139 — overlap: 32 ngrams, score: 0.585, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.36139
    [UNID] K.17731 — overlap: 26 ngrams, score: 0.557, lines: 6
           desc: tuquntu. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17731
    [UNID] K.21568 — overlap: 25 ngrams, score: 0.509, lines: 5
           desc: List of Akkadian words. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21568
    [UNID] Rm-II.486 — overlap: 24 ngrams, score: 0.610, lines: 6
           desc: Fragment of a clay cylinder, 5 lines of inscription, Neo-Ass
           view: https://www.ebl.lmu.de/library/Rm-II.486
    [UNID] K.15875 — overlap: 24 ngrams, score: 0.548, lines: 2
           desc: Fragment of a clay tablet; from lower half of reverse. colop
           view: https://www.ebl.lmu.de/library/K.15875
    [UNID] 2023,6003.723 — overlap: 21 ngrams, score: 0.559, lines: 8
           view: https://www.ebl.lmu.de/library/2023,6003.723
    [UNID] K.17580 — overlap: 20 ngrams, score: 0.575, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17580
    [UNID] K.18820 — overlap: 19 ngrams, score: 0.728, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18820
    [UNID] K.22656 — overlap: 19 ngrams, score: 0.620, lines: 4
           view: https://www.ebl.lmu.de/library/K.22656
    [UNID] BM.41219 — overlap: 18 ngrams, score: 0.591, lines: 6
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.41219
    [UNID] K.19238 — overlap: 17 ngrams, score: 0.719, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19238
    [UNID] K.18789 — overlap: 17 ngrams, score: 0.667, lines: 5
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.18789
    [other] K.19040 — overlap: 17 ngrams, score: 0.638, lines: 7
           desc: Omens. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19040
    [UNID] 1880,0617.2600 — overlap: 17 ngrams, score: 0.552, lines: 7
           view: https://www.ebl.lmu.de/library/1880,0617.2600
    ... and 63 more

------------------------------------------------------------------------
  GAP: Tablet V, lines 247–248 (2 lines)
------------------------------------------------------------------------
  Context before gap:
    [i]šmē-ma humbāba [ ... ]
    [iššī]-ma rēšīšu humb[āba ana pān šamaš ibakki]
    [ana pān šarūrī ša šamaš illakā dimāšu]
    (EN: [his tears flowing under the rays of the sun:])
  >>> 2 LINE(S) MISSING <<<
  Context after gap:
    enk[īdu pâšu īpuš-ma iqabbi izakkara ana gilgāmeš]
    ibr[ī iṣṣūra bār-ma]
    êšam [illakū atmūšu]
    (EN: Enkidu [opened his mouth to speak, saying to Gilgameš:])

  Candidate fragments by tablet (78 for Tablet V):

    [UNID] K.19450 — overlap: 41 ngrams, score: 0.504, lines: 6
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19450
    [UNID] BM.36139 — overlap: 32 ngrams, score: 0.585, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.36139
    [UNID] K.17731 — overlap: 26 ngrams, score: 0.557, lines: 6
           desc: tuquntu. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17731
    [UNID] K.21568 — overlap: 25 ngrams, score: 0.509, lines: 5
           desc: List of Akkadian words. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21568
    [UNID] Rm-II.486 — overlap: 24 ngrams, score: 0.610, lines: 6
           desc: Fragment of a clay cylinder, 5 lines of inscription, Neo-Ass
           view: https://www.ebl.lmu.de/library/Rm-II.486
    [UNID] K.15875 — overlap: 24 ngrams, score: 0.548, lines: 2
           desc: Fragment of a clay tablet; from lower half of reverse. colop
           view: https://www.ebl.lmu.de/library/K.15875
    [UNID] 2023,6003.723 — overlap: 21 ngrams, score: 0.559, lines: 8
           view: https://www.ebl.lmu.de/library/2023,6003.723
    [UNID] K.17580 — overlap: 20 ngrams, score: 0.575, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17580
    [UNID] K.18820 — overlap: 19 ngrams, score: 0.728, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18820
    [UNID] K.22656 — overlap: 19 ngrams, score: 0.620, lines: 4
           view: https://www.ebl.lmu.de/library/K.22656
    [UNID] BM.41219 — overlap: 18 ngrams, score: 0.591, lines: 6
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.41219
    [UNID] K.19238 — overlap: 17 ngrams, score: 0.719, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19238
    [UNID] K.18789 — overlap: 17 ngrams, score: 0.667, lines: 5
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.18789
    [other] K.19040 — overlap: 17 ngrams, score: 0.638, lines: 7
           desc: Omens. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19040
    [UNID] 1880,0617.2600 — overlap: 17 ngrams, score: 0.552, lines: 7
           view: https://www.ebl.lmu.de/library/1880,0617.2600
    ... and 63 more

------------------------------------------------------------------------
  GAP: Tablet V, lines 276–277 (3 lines)
------------------------------------------------------------------------
  Context before gap:
    išmē-ma humbāb[a] ... [ ... ]
    išš[ī-ma rēšīšu] hum[bāba ana pān šamaš ibakki]
    ana pān ša[rūrī ša šamaš illakā dimāšu]
    (EN: [his tears flowing] under the [rays of the sun:])
  >>> 3 LINE(S) MISSING <<<
  Context after gap:
    ay ... [ ... ]
    ay ulabbirū kilallān
    eli ibrīšu gilgāmeš enkīdu qēbira ai irši
    (EN: May they not […])

  Candidate fragments by tablet (78 for Tablet V):

    [UNID] K.19450 — overlap: 41 ngrams, score: 0.504, lines: 6
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19450
    [UNID] BM.36139 — overlap: 32 ngrams, score: 0.585, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.36139
    [UNID] K.17731 — overlap: 26 ngrams, score: 0.557, lines: 6
           desc: tuquntu. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17731
    [UNID] K.21568 — overlap: 25 ngrams, score: 0.509, lines: 5
           desc: List of Akkadian words. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21568
    [UNID] Rm-II.486 — overlap: 24 ngrams, score: 0.610, lines: 6
           desc: Fragment of a clay cylinder, 5 lines of inscription, Neo-Ass
           view: https://www.ebl.lmu.de/library/Rm-II.486
    [UNID] K.15875 — overlap: 24 ngrams, score: 0.548, lines: 2
           desc: Fragment of a clay tablet; from lower half of reverse. colop
           view: https://www.ebl.lmu.de/library/K.15875
    [UNID] 2023,6003.723 — overlap: 21 ngrams, score: 0.559, lines: 8
           view: https://www.ebl.lmu.de/library/2023,6003.723
    [UNID] K.17580 — overlap: 20 ngrams, score: 0.575, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17580
    [UNID] K.18820 — overlap: 19 ngrams, score: 0.728, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18820
    [UNID] K.22656 — overlap: 19 ngrams, score: 0.620, lines: 4
           view: https://www.ebl.lmu.de/library/K.22656
    [UNID] BM.41219 — overlap: 18 ngrams, score: 0.591, lines: 6
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.41219
    [UNID] K.19238 — overlap: 17 ngrams, score: 0.719, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19238
    [UNID] K.18789 — overlap: 17 ngrams, score: 0.667, lines: 5
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.18789
    [other] K.19040 — overlap: 17 ngrams, score: 0.638, lines: 7
           desc: Omens. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19040
    [UNID] 1880,0617.2600 — overlap: 17 ngrams, score: 0.552, lines: 7
           view: https://www.ebl.lmu.de/library/1880,0617.2600
    ... and 63 more

------------------------------------------------------------------------
  GAP: Tablet V, lines 293–299 (4 lines)
------------------------------------------------------------------------
  Context before gap:
    [ult]u qaqqadi išallal šinnī
    [ ... ] ṭuhdu ana šadî imqut
    [ ... ] ṭuhdu ana šadî imqut
    (EN: [ gore ] in plenty fell on the mountain.)
  >>> 4 LINE(S) MISSING <<<
  Context after gap:
    [ ... g]ilgāmeš irahhi[ṣ] qišta
    [ ... ] riqqī erēni šâšu ubbalu [ana ... ] ... ellil
    [enkīdu p]âšu īpuš-ma iqabbi izakkara ana gilgāmeš
    (EN: Gilgameš went trampling [through the] forest,)

  Candidate fragments by tablet (78 for Tablet V):

    [UNID] K.19450 — overlap: 41 ngrams, score: 0.504, lines: 6
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19450
    [UNID] BM.36139 — overlap: 32 ngrams, score: 0.585, lines: 5
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.36139
    [UNID] K.17731 — overlap: 26 ngrams, score: 0.557, lines: 6
           desc: tuquntu. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17731
    [UNID] K.21568 — overlap: 25 ngrams, score: 0.509, lines: 5
           desc: List of Akkadian words. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21568
    [UNID] Rm-II.486 — overlap: 24 ngrams, score: 0.610, lines: 6
           desc: Fragment of a clay cylinder, 5 lines of inscription, Neo-Ass
           view: https://www.ebl.lmu.de/library/Rm-II.486
    [UNID] K.15875 — overlap: 24 ngrams, score: 0.548, lines: 2
           desc: Fragment of a clay tablet; from lower half of reverse. colop
           view: https://www.ebl.lmu.de/library/K.15875
    [UNID] 2023,6003.723 — overlap: 21 ngrams, score: 0.559, lines: 8
           view: https://www.ebl.lmu.de/library/2023,6003.723
    [UNID] K.17580 — overlap: 20 ngrams, score: 0.575, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17580
    [UNID] K.18820 — overlap: 19 ngrams, score: 0.728, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18820
    [UNID] K.22656 — overlap: 19 ngrams, score: 0.620, lines: 4
           view: https://www.ebl.lmu.de/library/K.22656
    [UNID] BM.41219 — overlap: 18 ngrams, score: 0.591, lines: 6
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.41219
    [UNID] K.19238 — overlap: 17 ngrams, score: 0.719, lines: 9
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19238
    [UNID] K.18789 — overlap: 17 ngrams, score: 0.667, lines: 5
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.18789
    [other] K.19040 — overlap: 17 ngrams, score: 0.638, lines: 7
           desc: Omens. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19040
    [UNID] 1880,0617.2600 — overlap: 17 ngrams, score: 0.552, lines: 7
           view: https://www.ebl.lmu.de/library/1880,0617.2600
    ... and 63 more

------------------------------------------------------------------------
  GAP: Tablet VII, line 27
------------------------------------------------------------------------
  Context before gap:
    ibrī aššu mīnâ-ma imtallikū ilū rabûtu
    (EN: ‘My friend, for what reason were the great gods taking counsel?’)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    enkīdu p[âšu īpuš-ma iqabbi]
    izakkara [ana gilgāmeš]
    alka i[brī ... ]
    (EN: Enkidu [opened his mouth to speak,])

  Candidate fragments by tablet (57 for Tablet VII):

    [UNID] K.20817 — overlap: 46 ngrams, score: 0.552, lines: 7
           desc: Marked, 82-3-23. Late Babylonian. Akkadian love poetry.
           view: https://www.ebl.lmu.de/library/K.20817
    [UNID] BM.40035 — overlap: 45 ngrams, score: 0.504, lines: 5
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.40035
    [other] K.18674 — overlap: 30 ngrams, score: 0.589, lines: 7
           desc: Love lyrics? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18674
    [UNID] K.6379 — overlap: 30 ngrams, score: 0.505, lines: 3
           desc: Fragment of a clay tablet, 3 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.6379
    [UNID] K.19702 — overlap: 28 ngrams, score: 0.572, lines: 11
           desc: Ritual or omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19702
    [UNID] Rm.384 — overlap: 26 ngrams, score: 0.592, lines: 7
           desc: Fragment of a clay tablet, 5 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/Rm.384
    [UNID] K.18425 — overlap: 25 ngrams, score: 0.542, lines: 7
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18425
    [UNID] K.19955 — overlap: 23 ngrams, score: 0.509, lines: 3
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19955
    [UNID] 1881,0728.299 — overlap: 22 ngrams, score: 0.905, lines: 5
           view: https://www.ebl.lmu.de/library/1881,0728.299
    [UNID] K.20883 — overlap: 22 ngrams, score: 0.542, lines: 5
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20883
    [other] K.21894 — overlap: 21 ngrams, score: 0.538, lines: 6
           desc: Šumma alu. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21894
    [UNID] 1881,0728.283 — overlap: 19 ngrams, score: 0.578, lines: 5
           view: https://www.ebl.lmu.de/library/1881,0728.283
    [UNID] K.18456 — overlap: 19 ngrams, score: 0.504, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18456
    [UNID] K.20891 — overlap: 16 ngrams, score: 0.575, lines: 5
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.20891
    [UNID] K.21128 — overlap: 16 ngrams, score: 0.573, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21128
    ... and 42 more

------------------------------------------------------------------------
  GAP: Tablet VII, lines 34–35 (2 lines)
------------------------------------------------------------------------
  Context before gap:
    ina ... [ ... ]
    daltu [ ... ]
    aššu [ ... ]
    (EN: because … […]’)
  >>> 2 LINE(S) MISSING <<<
  Context after gap:
    ina ... [ ... ] ... [ ... ]
    enkīdu [ ... ] ittaši [īnīšu]
    itti dalti [ī]tammâ kī [ ... ]
    (EN: in … […] … […])

  Candidate fragments by tablet (57 for Tablet VII):

    [UNID] K.20817 — overlap: 46 ngrams, score: 0.552, lines: 7
           desc: Marked, 82-3-23. Late Babylonian. Akkadian love poetry.
           view: https://www.ebl.lmu.de/library/K.20817
    [UNID] BM.40035 — overlap: 45 ngrams, score: 0.504, lines: 5
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.40035
    [other] K.18674 — overlap: 30 ngrams, score: 0.589, lines: 7
           desc: Love lyrics? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18674
    [UNID] K.6379 — overlap: 30 ngrams, score: 0.505, lines: 3
           desc: Fragment of a clay tablet, 3 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.6379
    [UNID] K.19702 — overlap: 28 ngrams, score: 0.572, lines: 11
           desc: Ritual or omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19702
    [UNID] Rm.384 — overlap: 26 ngrams, score: 0.592, lines: 7
           desc: Fragment of a clay tablet, 5 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/Rm.384
    [UNID] K.18425 — overlap: 25 ngrams, score: 0.542, lines: 7
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18425
    [UNID] K.19955 — overlap: 23 ngrams, score: 0.509, lines: 3
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19955
    [UNID] 1881,0728.299 — overlap: 22 ngrams, score: 0.905, lines: 5
           view: https://www.ebl.lmu.de/library/1881,0728.299
    [UNID] K.20883 — overlap: 22 ngrams, score: 0.542, lines: 5
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20883
    [other] K.21894 — overlap: 21 ngrams, score: 0.538, lines: 6
           desc: Šumma alu. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21894
    [UNID] 1881,0728.283 — overlap: 19 ngrams, score: 0.578, lines: 5
           view: https://www.ebl.lmu.de/library/1881,0728.283
    [UNID] K.18456 — overlap: 19 ngrams, score: 0.504, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18456
    [UNID] K.20891 — overlap: 16 ngrams, score: 0.575, lines: 5
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.20891
    [UNID] K.21128 — overlap: 16 ngrams, score: 0.573, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21128
    ... and 42 more

------------------------------------------------------------------------
  GAP: Tablet VII, line 83
------------------------------------------------------------------------
  Context before gap:
    [lišm]e enlil māliku rabû ina mahrīka ikri[bīya?]
    [l]ū ut[nenni? ... ]
    [hurā]ṣa lā mīni ṣalamka lūpuš
    (EN: I will make a statue of you in gold without limit,)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    [ibrī ka]spa lā tanaddin hurāṣa l[ā ... ] ... lā [ ... ]
    [ša enl]il iqbû ul kī ša ilī ša ... [ ... ]
    [ša i]qbû ul itūr ul i[pšiṭ]
    (EN: ‘[My friend,] you must not give silver, you must not … gold, [you must] not […])

  Candidate fragments by tablet (57 for Tablet VII):

    [UNID] K.20817 — overlap: 46 ngrams, score: 0.552, lines: 7
           desc: Marked, 82-3-23. Late Babylonian. Akkadian love poetry.
           view: https://www.ebl.lmu.de/library/K.20817
    [UNID] BM.40035 — overlap: 45 ngrams, score: 0.504, lines: 5
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.40035
    [other] K.18674 — overlap: 30 ngrams, score: 0.589, lines: 7
           desc: Love lyrics? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18674
    [UNID] K.6379 — overlap: 30 ngrams, score: 0.505, lines: 3
           desc: Fragment of a clay tablet, 3 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.6379
    [UNID] K.19702 — overlap: 28 ngrams, score: 0.572, lines: 11
           desc: Ritual or omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19702
    [UNID] Rm.384 — overlap: 26 ngrams, score: 0.592, lines: 7
           desc: Fragment of a clay tablet, 5 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/Rm.384
    [UNID] K.18425 — overlap: 25 ngrams, score: 0.542, lines: 7
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18425
    [UNID] K.19955 — overlap: 23 ngrams, score: 0.509, lines: 3
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19955
    [UNID] 1881,0728.299 — overlap: 22 ngrams, score: 0.905, lines: 5
           view: https://www.ebl.lmu.de/library/1881,0728.299
    [UNID] K.20883 — overlap: 22 ngrams, score: 0.542, lines: 5
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20883
    [other] K.21894 — overlap: 21 ngrams, score: 0.538, lines: 6
           desc: Šumma alu. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21894
    [UNID] 1881,0728.283 — overlap: 19 ngrams, score: 0.578, lines: 5
           view: https://www.ebl.lmu.de/library/1881,0728.283
    [UNID] K.18456 — overlap: 19 ngrams, score: 0.504, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18456
    [UNID] K.20891 — overlap: 16 ngrams, score: 0.575, lines: 5
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.20891
    [UNID] K.21128 — overlap: 16 ngrams, score: 0.573, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21128
    ... and 42 more

------------------------------------------------------------------------
  GAP: Tablet VII, lines 124–126 (3 lines)
------------------------------------------------------------------------
  Context before gap:
    [ūr bītki] ai isēr itinnu
    [ ... l]irbiṣ qadû
    [ ... ai išš]akin qirētu
    (EN: ‘[Never in your house shall] banquet take place!)
  >>> 3 LINE(S) MISSING <<<
  Context after gap:
    [ ... lub]ār takilt[i ... ]
    ... sūni ... [ ... ]
    ša sūnšu ... [ ... ]
    (EN: ‘[…] purple raiment […])

  Candidate fragments by tablet (57 for Tablet VII):

    [UNID] K.20817 — overlap: 46 ngrams, score: 0.552, lines: 7
           desc: Marked, 82-3-23. Late Babylonian. Akkadian love poetry.
           view: https://www.ebl.lmu.de/library/K.20817
    [UNID] BM.40035 — overlap: 45 ngrams, score: 0.504, lines: 5
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.40035
    [other] K.18674 — overlap: 30 ngrams, score: 0.589, lines: 7
           desc: Love lyrics? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18674
    [UNID] K.6379 — overlap: 30 ngrams, score: 0.505, lines: 3
           desc: Fragment of a clay tablet, 3 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.6379
    [UNID] K.19702 — overlap: 28 ngrams, score: 0.572, lines: 11
           desc: Ritual or omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19702
    [UNID] Rm.384 — overlap: 26 ngrams, score: 0.592, lines: 7
           desc: Fragment of a clay tablet, 5 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/Rm.384
    [UNID] K.18425 — overlap: 25 ngrams, score: 0.542, lines: 7
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18425
    [UNID] K.19955 — overlap: 23 ngrams, score: 0.509, lines: 3
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19955
    [UNID] 1881,0728.299 — overlap: 22 ngrams, score: 0.905, lines: 5
           view: https://www.ebl.lmu.de/library/1881,0728.299
    [UNID] K.20883 — overlap: 22 ngrams, score: 0.542, lines: 5
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20883
    [other] K.21894 — overlap: 21 ngrams, score: 0.538, lines: 6
           desc: Šumma alu. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21894
    [UNID] 1881,0728.283 — overlap: 19 ngrams, score: 0.578, lines: 5
           view: https://www.ebl.lmu.de/library/1881,0728.283
    [UNID] K.18456 — overlap: 19 ngrams, score: 0.504, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18456
    [UNID] K.20891 — overlap: 16 ngrams, score: 0.575, lines: 5
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.20891
    [UNID] K.21128 — overlap: 16 ngrams, score: 0.573, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21128
    ... and 42 more

------------------------------------------------------------------------
  GAP: Tablet VII, lines 179–181 (3 lines)
------------------------------------------------------------------------
  Context before gap:
    šūzibanni ibr[ī ... ] ...
    taplahšū-m[a ... ]
    atta ... [ ... ]
    (EN: You … […]’)
  >>> 3 LINE(S) MISSING <<<
  Context after gap:
    [imhaṣanni kīm]a sum[mi yâ]ši utterranni
    [iks]ī-ma kīma iṣṣūri idīya
    [ṣ]abtanni ireddânni ana bīt eklēti šubat irkalla
    (EN: ‘[ He struck ]  me , he turned me into a dove.)

  Candidate fragments by tablet (57 for Tablet VII):

    [UNID] K.20817 — overlap: 46 ngrams, score: 0.552, lines: 7
           desc: Marked, 82-3-23. Late Babylonian. Akkadian love poetry.
           view: https://www.ebl.lmu.de/library/K.20817
    [UNID] BM.40035 — overlap: 45 ngrams, score: 0.504, lines: 5
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.40035
    [other] K.18674 — overlap: 30 ngrams, score: 0.589, lines: 7
           desc: Love lyrics? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18674
    [UNID] K.6379 — overlap: 30 ngrams, score: 0.505, lines: 3
           desc: Fragment of a clay tablet, 3 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.6379
    [UNID] K.19702 — overlap: 28 ngrams, score: 0.572, lines: 11
           desc: Ritual or omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19702
    [UNID] Rm.384 — overlap: 26 ngrams, score: 0.592, lines: 7
           desc: Fragment of a clay tablet, 5 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/Rm.384
    [UNID] K.18425 — overlap: 25 ngrams, score: 0.542, lines: 7
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18425
    [UNID] K.19955 — overlap: 23 ngrams, score: 0.509, lines: 3
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19955
    [UNID] 1881,0728.299 — overlap: 22 ngrams, score: 0.905, lines: 5
           view: https://www.ebl.lmu.de/library/1881,0728.299
    [UNID] K.20883 — overlap: 22 ngrams, score: 0.542, lines: 5
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20883
    [other] K.21894 — overlap: 21 ngrams, score: 0.538, lines: 6
           desc: Šumma alu. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21894
    [UNID] 1881,0728.283 — overlap: 19 ngrams, score: 0.578, lines: 5
           view: https://www.ebl.lmu.de/library/1881,0728.283
    [UNID] K.18456 — overlap: 19 ngrams, score: 0.504, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18456
    [UNID] K.20891 — overlap: 16 ngrams, score: 0.575, lines: 5
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.20891
    [UNID] K.21128 — overlap: 16 ngrams, score: 0.573, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21128
    ... and 42 more

------------------------------------------------------------------------
  GAP: Tablet VII, lines 211–213 (3 lines)
------------------------------------------------------------------------
  Context before gap:
    [mannum-ma? ... ] ubla
    [ ... ušt]ērsi
    [ ... k]imāhu
    (EN: […] tomb.”)
  >>> 3 LINE(S) MISSING <<<
  Context after gap:
    [ ... erešk]igal
    [ ... ] abūbu
    [ ... ] ...
    (EN: […] Ereškigal.)

  Candidate fragments by tablet (57 for Tablet VII):

    [UNID] K.20817 — overlap: 46 ngrams, score: 0.552, lines: 7
           desc: Marked, 82-3-23. Late Babylonian. Akkadian love poetry.
           view: https://www.ebl.lmu.de/library/K.20817
    [UNID] BM.40035 — overlap: 45 ngrams, score: 0.504, lines: 5
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.40035
    [other] K.18674 — overlap: 30 ngrams, score: 0.589, lines: 7
           desc: Love lyrics? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18674
    [UNID] K.6379 — overlap: 30 ngrams, score: 0.505, lines: 3
           desc: Fragment of a clay tablet, 3 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.6379
    [UNID] K.19702 — overlap: 28 ngrams, score: 0.572, lines: 11
           desc: Ritual or omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19702
    [UNID] Rm.384 — overlap: 26 ngrams, score: 0.592, lines: 7
           desc: Fragment of a clay tablet, 5 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/Rm.384
    [UNID] K.18425 — overlap: 25 ngrams, score: 0.542, lines: 7
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18425
    [UNID] K.19955 — overlap: 23 ngrams, score: 0.509, lines: 3
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19955
    [UNID] 1881,0728.299 — overlap: 22 ngrams, score: 0.905, lines: 5
           view: https://www.ebl.lmu.de/library/1881,0728.299
    [UNID] K.20883 — overlap: 22 ngrams, score: 0.542, lines: 5
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20883
    [other] K.21894 — overlap: 21 ngrams, score: 0.538, lines: 6
           desc: Šumma alu. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21894
    [UNID] 1881,0728.283 — overlap: 19 ngrams, score: 0.578, lines: 5
           view: https://www.ebl.lmu.de/library/1881,0728.283
    [UNID] K.18456 — overlap: 19 ngrams, score: 0.504, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18456
    [UNID] K.20891 — overlap: 16 ngrams, score: 0.575, lines: 5
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.20891
    [UNID] K.21128 — overlap: 16 ngrams, score: 0.573, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21128
    ... and 42 more

------------------------------------------------------------------------
  GAP: Tablet VII, lines 216–220 (3 lines)
------------------------------------------------------------------------
  Context before gap:
    [ ... ] ...
    [ ... erešk]igal
    [ ... ] abūbu
    (EN: […] the deluge.’)
  >>> 3 LINE(S) MISSING <<<
  Context after gap:
    [ ... āt]amar zumuršu
    [ ... ] ...
    [ ... ] ...
    (EN: ‘[…] I saw his person.’)

  Candidate fragments by tablet (57 for Tablet VII):

    [UNID] K.20817 — overlap: 46 ngrams, score: 0.552, lines: 7
           desc: Marked, 82-3-23. Late Babylonian. Akkadian love poetry.
           view: https://www.ebl.lmu.de/library/K.20817
    [UNID] BM.40035 — overlap: 45 ngrams, score: 0.504, lines: 5
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.40035
    [other] K.18674 — overlap: 30 ngrams, score: 0.589, lines: 7
           desc: Love lyrics? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18674
    [UNID] K.6379 — overlap: 30 ngrams, score: 0.505, lines: 3
           desc: Fragment of a clay tablet, 3 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.6379
    [UNID] K.19702 — overlap: 28 ngrams, score: 0.572, lines: 11
           desc: Ritual or omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19702
    [UNID] Rm.384 — overlap: 26 ngrams, score: 0.592, lines: 7
           desc: Fragment of a clay tablet, 5 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/Rm.384
    [UNID] K.18425 — overlap: 25 ngrams, score: 0.542, lines: 7
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18425
    [UNID] K.19955 — overlap: 23 ngrams, score: 0.509, lines: 3
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19955
    [UNID] 1881,0728.299 — overlap: 22 ngrams, score: 0.905, lines: 5
           view: https://www.ebl.lmu.de/library/1881,0728.299
    [UNID] K.20883 — overlap: 22 ngrams, score: 0.542, lines: 5
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20883
    [other] K.21894 — overlap: 21 ngrams, score: 0.538, lines: 6
           desc: Šumma alu. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21894
    [UNID] 1881,0728.283 — overlap: 19 ngrams, score: 0.578, lines: 5
           view: https://www.ebl.lmu.de/library/1881,0728.283
    [UNID] K.18456 — overlap: 19 ngrams, score: 0.504, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18456
    [UNID] K.20891 — overlap: 16 ngrams, score: 0.575, lines: 5
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.20891
    [UNID] K.21128 — overlap: 16 ngrams, score: 0.573, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21128
    ... and 42 more

------------------------------------------------------------------------
  GAP: Tablet VII, lines 222–250 (7 lines)
------------------------------------------------------------------------
  Context before gap:
    [ ... ] ...
    [ ... ] ...
    [ ... āt]amar zumuršu
    (EN: ‘[…] I saw his person.’)
  >>> 7 LINE(S) MISSING <<<
  Context after gap:
    š[a ittīka attall]aku kalû marṣ[āti]
    hus[sanni ibr]ī mimmû attallaku ē [tamši]
    ibrī īmur šutta ša lā ... [ ... ]
    (EN: ‘(Me) who [endured] all hardships [with you,])

  Candidate fragments by tablet (57 for Tablet VII):

    [UNID] K.20817 — overlap: 46 ngrams, score: 0.552, lines: 7
           desc: Marked, 82-3-23. Late Babylonian. Akkadian love poetry.
           view: https://www.ebl.lmu.de/library/K.20817
    [UNID] BM.40035 — overlap: 45 ngrams, score: 0.504, lines: 5
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.40035
    [other] K.18674 — overlap: 30 ngrams, score: 0.589, lines: 7
           desc: Love lyrics? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18674
    [UNID] K.6379 — overlap: 30 ngrams, score: 0.505, lines: 3
           desc: Fragment of a clay tablet, 3 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.6379
    [UNID] K.19702 — overlap: 28 ngrams, score: 0.572, lines: 11
           desc: Ritual or omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19702
    [UNID] Rm.384 — overlap: 26 ngrams, score: 0.592, lines: 7
           desc: Fragment of a clay tablet, 5 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/Rm.384
    [UNID] K.18425 — overlap: 25 ngrams, score: 0.542, lines: 7
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18425
    [UNID] K.19955 — overlap: 23 ngrams, score: 0.509, lines: 3
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19955
    [UNID] 1881,0728.299 — overlap: 22 ngrams, score: 0.905, lines: 5
           view: https://www.ebl.lmu.de/library/1881,0728.299
    [UNID] K.20883 — overlap: 22 ngrams, score: 0.542, lines: 5
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20883
    [other] K.21894 — overlap: 21 ngrams, score: 0.538, lines: 6
           desc: Šumma alu. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21894
    [UNID] 1881,0728.283 — overlap: 19 ngrams, score: 0.578, lines: 5
           view: https://www.ebl.lmu.de/library/1881,0728.283
    [UNID] K.18456 — overlap: 19 ngrams, score: 0.504, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18456
    [UNID] K.20891 — overlap: 16 ngrams, score: 0.575, lines: 5
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.20891
    [UNID] K.21128 — overlap: 16 ngrams, score: 0.573, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21128
    ... and 42 more

------------------------------------------------------------------------
  GAP: Tablet VII, line 298
------------------------------------------------------------------------
  Context before gap:
    ādur tāhāzam-ma [ ... ]
    ibrī ša ina tāh[āzi imqutu ... ]
    anāku ina t[āhāzi? ... ]
    (EN: but I, [ I do not fall ] in [ combat, and shall make not my name .])
  >>> 1 LINE(S) MISSING <<<

  Candidate fragments by tablet (57 for Tablet VII):

    [UNID] K.20817 — overlap: 46 ngrams, score: 0.552, lines: 7
           desc: Marked, 82-3-23. Late Babylonian. Akkadian love poetry.
           view: https://www.ebl.lmu.de/library/K.20817
    [UNID] BM.40035 — overlap: 45 ngrams, score: 0.504, lines: 5
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.40035
    [other] K.18674 — overlap: 30 ngrams, score: 0.589, lines: 7
           desc: Love lyrics? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18674
    [UNID] K.6379 — overlap: 30 ngrams, score: 0.505, lines: 3
           desc: Fragment of a clay tablet, 3 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.6379
    [UNID] K.19702 — overlap: 28 ngrams, score: 0.572, lines: 11
           desc: Ritual or omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19702
    [UNID] Rm.384 — overlap: 26 ngrams, score: 0.592, lines: 7
           desc: Fragment of a clay tablet, 5 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/Rm.384
    [UNID] K.18425 — overlap: 25 ngrams, score: 0.542, lines: 7
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18425
    [UNID] K.19955 — overlap: 23 ngrams, score: 0.509, lines: 3
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19955
    [UNID] 1881,0728.299 — overlap: 22 ngrams, score: 0.905, lines: 5
           view: https://www.ebl.lmu.de/library/1881,0728.299
    [UNID] K.20883 — overlap: 22 ngrams, score: 0.542, lines: 5
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20883
    [other] K.21894 — overlap: 21 ngrams, score: 0.538, lines: 6
           desc: Šumma alu. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21894
    [UNID] 1881,0728.283 — overlap: 19 ngrams, score: 0.578, lines: 5
           view: https://www.ebl.lmu.de/library/1881,0728.283
    [UNID] K.18456 — overlap: 19 ngrams, score: 0.504, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18456
    [UNID] K.20891 — overlap: 16 ngrams, score: 0.575, lines: 5
           desc: Late Babylonian.
           view: https://www.ebl.lmu.de/library/K.20891
    [UNID] K.21128 — overlap: 16 ngrams, score: 0.573, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21128
    ... and 42 more

------------------------------------------------------------------------
  GAP: Tablet VIII, lines 78–79 (2 lines)
------------------------------------------------------------------------
  Context before gap:
    [ ... ] ... libbašu ub[la ... ]
    [ibaqqa]m u itabbak qunnunt[a pērta]
    inassah (u) inaddi damqūti aša[kkiš ( ... ) ]
    (EN: tearing off his finery and casting it away, […  like ] something taboo.)
  >>> 2 LINE(S) MISSING <<<
  Context after gap:
    [ušnālkā-ma ina mayyāli rabî]
    ina mayyā[l taknî ušnālkā-ma]
    ušeššebka [šubta nēhta šubat šumēli]
    (EN: ‘[I shall lay you out on a great bed,])

  Candidate fragments by tablet (36 for Tablet VIII):

    [UNID] K.21645 — overlap: 30 ngrams, score: 0.584, lines: 4
           desc: Late Babylonian. Literary/religious?
           view: https://www.ebl.lmu.de/library/K.21645
    [other] Sm.1215 — overlap: 25 ngrams, score: 0.608, lines: 5
           desc: Fragment of a clay tablet, 5 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/Sm.1215
    [UNID] K.15057 — overlap: 24 ngrams, score: 0.562, lines: 9
           desc: Fragment of a clay tablet; from right side. letter, 7 lines 
           view: https://www.ebl.lmu.de/library/K.15057
    [UNID] K.19451 — overlap: 23 ngrams, score: 0.566, lines: 5
           desc: Royal dedication inscription. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19451
    [UNID] K.17843 — overlap: 23 ngrams, score: 0.504, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17843
    [UNID] K.22147 — overlap: 21 ngrams, score: 0.597, lines: 5
           desc: Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.22147
    [UNID] K.18829 — overlap: 19 ngrams, score: 0.576, lines: 8
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18829
    [UNID] K.14316 — overlap: 17 ngrams, score: 0.547, lines: 8
           desc: Fragment of a clay tablet; from middle. explanatory list of 
           view: https://www.ebl.lmu.de/library/K.14316
    [UNID] K.15130 — overlap: 14 ngrams, score: 0.787, lines: 5
           desc: Fragment of a clay tablet; from middle. vocabulary ?, 4 line
           view: https://www.ebl.lmu.de/library/K.15130
    [UNID] K.21342 — overlap: 14 ngrams, score: 0.544, lines: 4
           desc: Colophon? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21342
    [UNID] K.19156 — overlap: 13 ngrams, score: 0.564, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19156
    [UNID] BM.39125 — overlap: 13 ngrams, score: 0.519, lines: 5
           desc: Bilingual incantation.
           view: https://www.ebl.lmu.de/library/BM.39125
    [UNID] K.22632 — overlap: 12 ngrams, score: 1.000, lines: 5
           view: https://www.ebl.lmu.de/library/K.22632
    [UNID] K.19288 — overlap: 12 ngrams, score: 0.580, lines: 6
           desc: Neo-Assyrian legal, conveyance.
           view: https://www.ebl.lmu.de/library/K.19288
    [UNID] K.19422 — overlap: 11 ngrams, score: 0.886, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19422
    ... and 21 more

------------------------------------------------------------------------
  GAP: Tablet VIII, line 93
------------------------------------------------------------------------
  Context before gap:
    u anāku arkīk[a ušaššâ mal]â pagrī
    altabbiš-ma mašak l[abbim-ma arap]pud ṣēra
    mimmû šēri ina namāri
    (EN: At the very first light of dawn,)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    riksīšu ipṭur šukutta īmur
    ṣurru? sānd[u ... ] ... parūtu
    [ ... ] ... eteppuš(u)
    (EN: He undid its sealings, he inspected the jewellery:)

  Candidate fragments by tablet (36 for Tablet VIII):

    [UNID] K.21645 — overlap: 30 ngrams, score: 0.584, lines: 4
           desc: Late Babylonian. Literary/religious?
           view: https://www.ebl.lmu.de/library/K.21645
    [other] Sm.1215 — overlap: 25 ngrams, score: 0.608, lines: 5
           desc: Fragment of a clay tablet, 5 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/Sm.1215
    [UNID] K.15057 — overlap: 24 ngrams, score: 0.562, lines: 9
           desc: Fragment of a clay tablet; from right side. letter, 7 lines 
           view: https://www.ebl.lmu.de/library/K.15057
    [UNID] K.19451 — overlap: 23 ngrams, score: 0.566, lines: 5
           desc: Royal dedication inscription. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19451
    [UNID] K.17843 — overlap: 23 ngrams, score: 0.504, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17843
    [UNID] K.22147 — overlap: 21 ngrams, score: 0.597, lines: 5
           desc: Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.22147
    [UNID] K.18829 — overlap: 19 ngrams, score: 0.576, lines: 8
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18829
    [UNID] K.14316 — overlap: 17 ngrams, score: 0.547, lines: 8
           desc: Fragment of a clay tablet; from middle. explanatory list of 
           view: https://www.ebl.lmu.de/library/K.14316
    [UNID] K.15130 — overlap: 14 ngrams, score: 0.787, lines: 5
           desc: Fragment of a clay tablet; from middle. vocabulary ?, 4 line
           view: https://www.ebl.lmu.de/library/K.15130
    [UNID] K.21342 — overlap: 14 ngrams, score: 0.544, lines: 4
           desc: Colophon? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21342
    [UNID] K.19156 — overlap: 13 ngrams, score: 0.564, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19156
    [UNID] BM.39125 — overlap: 13 ngrams, score: 0.519, lines: 5
           desc: Bilingual incantation.
           view: https://www.ebl.lmu.de/library/BM.39125
    [UNID] K.22632 — overlap: 12 ngrams, score: 1.000, lines: 5
           view: https://www.ebl.lmu.de/library/K.22632
    [UNID] K.19288 — overlap: 12 ngrams, score: 0.580, lines: 6
           desc: Neo-Assyrian legal, conveyance.
           view: https://www.ebl.lmu.de/library/K.19288
    [UNID] K.19422 — overlap: 11 ngrams, score: 0.886, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19422
    ... and 21 more

------------------------------------------------------------------------
  GAP: Tablet VIII, line 103
------------------------------------------------------------------------
  Context before gap:
    [ ... ša ... m]ana hurāṣi ištakan ana ibrīšu
    [ ... ša ... m]ana hurāṣi ištakan ana ibrīšu
    [ ... ša ... m]ana hurāṣi ištakan ana ibrīšu
    (EN: [… of x] minas of gold he provided for his friend.)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    [ ... ] ... birīšunu šalāšā mana hurāṣa ṣabtu
    [ ... ] ... ištakan ana ibrīšu
    [ ... ] ... ištakan ana ibrīšu
    (EN: [… ] between them, mounted in thirty minas of gold,)

  Candidate fragments by tablet (36 for Tablet VIII):

    [UNID] K.21645 — overlap: 30 ngrams, score: 0.584, lines: 4
           desc: Late Babylonian. Literary/religious?
           view: https://www.ebl.lmu.de/library/K.21645
    [other] Sm.1215 — overlap: 25 ngrams, score: 0.608, lines: 5
           desc: Fragment of a clay tablet, 5 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/Sm.1215
    [UNID] K.15057 — overlap: 24 ngrams, score: 0.562, lines: 9
           desc: Fragment of a clay tablet; from right side. letter, 7 lines 
           view: https://www.ebl.lmu.de/library/K.15057
    [UNID] K.19451 — overlap: 23 ngrams, score: 0.566, lines: 5
           desc: Royal dedication inscription. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19451
    [UNID] K.17843 — overlap: 23 ngrams, score: 0.504, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17843
    [UNID] K.22147 — overlap: 21 ngrams, score: 0.597, lines: 5
           desc: Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.22147
    [UNID] K.18829 — overlap: 19 ngrams, score: 0.576, lines: 8
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18829
    [UNID] K.14316 — overlap: 17 ngrams, score: 0.547, lines: 8
           desc: Fragment of a clay tablet; from middle. explanatory list of 
           view: https://www.ebl.lmu.de/library/K.14316
    [UNID] K.15130 — overlap: 14 ngrams, score: 0.787, lines: 5
           desc: Fragment of a clay tablet; from middle. vocabulary ?, 4 line
           view: https://www.ebl.lmu.de/library/K.15130
    [UNID] K.21342 — overlap: 14 ngrams, score: 0.544, lines: 4
           desc: Colophon? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21342
    [UNID] K.19156 — overlap: 13 ngrams, score: 0.564, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19156
    [UNID] BM.39125 — overlap: 13 ngrams, score: 0.519, lines: 5
           desc: Bilingual incantation.
           view: https://www.ebl.lmu.de/library/BM.39125
    [UNID] K.22632 — overlap: 12 ngrams, score: 1.000, lines: 5
           view: https://www.ebl.lmu.de/library/K.22632
    [UNID] K.19288 — overlap: 12 ngrams, score: 0.580, lines: 6
           desc: Neo-Assyrian legal, conveyance.
           view: https://www.ebl.lmu.de/library/K.19288
    [UNID] K.19422 — overlap: 11 ngrams, score: 0.886, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19422
    ... and 21 more

------------------------------------------------------------------------
  GAP: Tablet VIII, line 144
------------------------------------------------------------------------
  Context before gap:
    lim[hur bēlet-ilī šarratu?] rabītu
    ana pān [ibrīya lū hadât-ma] idāšu lillik
    šabba uq[nî? ... ]
    (EN: A flask of lapis [lazuli, …])
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    ana ereš[k]ig[al šarrat erṣeti šamaš uktallim]
    limhur erešk[igal] š[arrat erṣeti rapašti]
    ana pān i[brīya] l[ū hadât-ma idāšu lillik]
    (EN: for Ereškigal, [the queen of the Netherworld, he displayed to Šamaš:])

  Candidate fragments by tablet (36 for Tablet VIII):

    [UNID] K.21645 — overlap: 30 ngrams, score: 0.584, lines: 4
           desc: Late Babylonian. Literary/religious?
           view: https://www.ebl.lmu.de/library/K.21645
    [other] Sm.1215 — overlap: 25 ngrams, score: 0.608, lines: 5
           desc: Fragment of a clay tablet, 5 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/Sm.1215
    [UNID] K.15057 — overlap: 24 ngrams, score: 0.562, lines: 9
           desc: Fragment of a clay tablet; from right side. letter, 7 lines 
           view: https://www.ebl.lmu.de/library/K.15057
    [UNID] K.19451 — overlap: 23 ngrams, score: 0.566, lines: 5
           desc: Royal dedication inscription. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19451
    [UNID] K.17843 — overlap: 23 ngrams, score: 0.504, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17843
    [UNID] K.22147 — overlap: 21 ngrams, score: 0.597, lines: 5
           desc: Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.22147
    [UNID] K.18829 — overlap: 19 ngrams, score: 0.576, lines: 8
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18829
    [UNID] K.14316 — overlap: 17 ngrams, score: 0.547, lines: 8
           desc: Fragment of a clay tablet; from middle. explanatory list of 
           view: https://www.ebl.lmu.de/library/K.14316
    [UNID] K.15130 — overlap: 14 ngrams, score: 0.787, lines: 5
           desc: Fragment of a clay tablet; from middle. vocabulary ?, 4 line
           view: https://www.ebl.lmu.de/library/K.15130
    [UNID] K.21342 — overlap: 14 ngrams, score: 0.544, lines: 4
           desc: Colophon? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21342
    [UNID] K.19156 — overlap: 13 ngrams, score: 0.564, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19156
    [UNID] BM.39125 — overlap: 13 ngrams, score: 0.519, lines: 5
           desc: Bilingual incantation.
           view: https://www.ebl.lmu.de/library/BM.39125
    [UNID] K.22632 — overlap: 12 ngrams, score: 1.000, lines: 5
           view: https://www.ebl.lmu.de/library/K.22632
    [UNID] K.19288 — overlap: 12 ngrams, score: 0.580, lines: 6
           desc: Neo-Assyrian legal, conveyance.
           view: https://www.ebl.lmu.de/library/K.19288
    [UNID] K.19422 — overlap: 11 ngrams, score: 0.886, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19422
    ... and 21 more

------------------------------------------------------------------------
  GAP: Tablet VIII, lines 157–158 (2 lines)
------------------------------------------------------------------------
  Context before gap:
    ana n[amtar sukkal erṣeti šamaš uktallim]
    limhur [namtar sukkal erṣeti rapašti]
    [ana pān ibrīya lū hadī-ma idāšu lillik]
    (EN: ‘[may he welcome my friend and so walk at his side!]’)
  >>> 2 LINE(S) MISSING <<<
  Context after gap:
    an[a hušbiša abarakkat erṣeti šamaš uktallim]
    l[imhur hušbiša abarakkat erṣeti rapašti]
    [ana pān ibrīya lū hadât-ma idāšu lillik]
    (EN: for [Ḫušbišag, the stewardess of the Netherworld, he displayed to Šamaš:])

  Candidate fragments by tablet (36 for Tablet VIII):

    [UNID] K.21645 — overlap: 30 ngrams, score: 0.584, lines: 4
           desc: Late Babylonian. Literary/religious?
           view: https://www.ebl.lmu.de/library/K.21645
    [other] Sm.1215 — overlap: 25 ngrams, score: 0.608, lines: 5
           desc: Fragment of a clay tablet, 5 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/Sm.1215
    [UNID] K.15057 — overlap: 24 ngrams, score: 0.562, lines: 9
           desc: Fragment of a clay tablet; from right side. letter, 7 lines 
           view: https://www.ebl.lmu.de/library/K.15057
    [UNID] K.19451 — overlap: 23 ngrams, score: 0.566, lines: 5
           desc: Royal dedication inscription. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19451
    [UNID] K.17843 — overlap: 23 ngrams, score: 0.504, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17843
    [UNID] K.22147 — overlap: 21 ngrams, score: 0.597, lines: 5
           desc: Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.22147
    [UNID] K.18829 — overlap: 19 ngrams, score: 0.576, lines: 8
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18829
    [UNID] K.14316 — overlap: 17 ngrams, score: 0.547, lines: 8
           desc: Fragment of a clay tablet; from middle. explanatory list of 
           view: https://www.ebl.lmu.de/library/K.14316
    [UNID] K.15130 — overlap: 14 ngrams, score: 0.787, lines: 5
           desc: Fragment of a clay tablet; from middle. vocabulary ?, 4 line
           view: https://www.ebl.lmu.de/library/K.15130
    [UNID] K.21342 — overlap: 14 ngrams, score: 0.544, lines: 4
           desc: Colophon? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21342
    [UNID] K.19156 — overlap: 13 ngrams, score: 0.564, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19156
    [UNID] BM.39125 — overlap: 13 ngrams, score: 0.519, lines: 5
           desc: Bilingual incantation.
           view: https://www.ebl.lmu.de/library/BM.39125
    [UNID] K.22632 — overlap: 12 ngrams, score: 1.000, lines: 5
           view: https://www.ebl.lmu.de/library/K.22632
    [UNID] K.19288 — overlap: 12 ngrams, score: 0.580, lines: 6
           desc: Neo-Assyrian legal, conveyance.
           view: https://www.ebl.lmu.de/library/K.19288
    [UNID] K.19422 — overlap: 11 ngrams, score: 0.886, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19422
    ... and 21 more

------------------------------------------------------------------------
  GAP: Tablet VIII, lines 204–205 (2 lines)
------------------------------------------------------------------------
  Context before gap:
    [ana ... rabî šamaš uk]tallim
    [ ... ] rabî
    [ana pān ibrīya hadī-ma idāšu] lillik
    (EN: [may he welcome my friend and] so walk [at his side!]’)
  >>> 2 LINE(S) MISSING <<<
  Context after gap:
    [ ... ] erēni
    [ ... ] ... [ ... ]
    [ ... ] ... ša ... [ ... ]
    (EN: […of ] cedar)

  Candidate fragments by tablet (36 for Tablet VIII):

    [UNID] K.21645 — overlap: 30 ngrams, score: 0.584, lines: 4
           desc: Late Babylonian. Literary/religious?
           view: https://www.ebl.lmu.de/library/K.21645
    [other] Sm.1215 — overlap: 25 ngrams, score: 0.608, lines: 5
           desc: Fragment of a clay tablet, 5 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/Sm.1215
    [UNID] K.15057 — overlap: 24 ngrams, score: 0.562, lines: 9
           desc: Fragment of a clay tablet; from right side. letter, 7 lines 
           view: https://www.ebl.lmu.de/library/K.15057
    [UNID] K.19451 — overlap: 23 ngrams, score: 0.566, lines: 5
           desc: Royal dedication inscription. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19451
    [UNID] K.17843 — overlap: 23 ngrams, score: 0.504, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17843
    [UNID] K.22147 — overlap: 21 ngrams, score: 0.597, lines: 5
           desc: Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.22147
    [UNID] K.18829 — overlap: 19 ngrams, score: 0.576, lines: 8
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18829
    [UNID] K.14316 — overlap: 17 ngrams, score: 0.547, lines: 8
           desc: Fragment of a clay tablet; from middle. explanatory list of 
           view: https://www.ebl.lmu.de/library/K.14316
    [UNID] K.15130 — overlap: 14 ngrams, score: 0.787, lines: 5
           desc: Fragment of a clay tablet; from middle. vocabulary ?, 4 line
           view: https://www.ebl.lmu.de/library/K.15130
    [UNID] K.21342 — overlap: 14 ngrams, score: 0.544, lines: 4
           desc: Colophon? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21342
    [UNID] K.19156 — overlap: 13 ngrams, score: 0.564, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19156
    [UNID] BM.39125 — overlap: 13 ngrams, score: 0.519, lines: 5
           desc: Bilingual incantation.
           view: https://www.ebl.lmu.de/library/BM.39125
    [UNID] K.22632 — overlap: 12 ngrams, score: 1.000, lines: 5
           view: https://www.ebl.lmu.de/library/K.22632
    [UNID] K.19288 — overlap: 12 ngrams, score: 0.580, lines: 6
           desc: Neo-Assyrian legal, conveyance.
           view: https://www.ebl.lmu.de/library/K.19288
    [UNID] K.19422 — overlap: 11 ngrams, score: 0.886, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19422
    ... and 21 more

------------------------------------------------------------------------
  GAP: Tablet VIII, line 207
------------------------------------------------------------------------
  Context before gap:
    [ ... ] ...
    [ ... ]
    [ ... ] erēni
    (EN: […of ] cedar)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    [ ... ] ... ša ... [ ... ]
    [...]-šunu-ma ... šumšunu [ ... ]
    [ ... d]ayyān anunnak[kī ... ]
    (EN: ‘[…] … which we … […])

  Candidate fragments by tablet (36 for Tablet VIII):

    [UNID] K.21645 — overlap: 30 ngrams, score: 0.584, lines: 4
           desc: Late Babylonian. Literary/religious?
           view: https://www.ebl.lmu.de/library/K.21645
    [other] Sm.1215 — overlap: 25 ngrams, score: 0.608, lines: 5
           desc: Fragment of a clay tablet, 5 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/Sm.1215
    [UNID] K.15057 — overlap: 24 ngrams, score: 0.562, lines: 9
           desc: Fragment of a clay tablet; from right side. letter, 7 lines 
           view: https://www.ebl.lmu.de/library/K.15057
    [UNID] K.19451 — overlap: 23 ngrams, score: 0.566, lines: 5
           desc: Royal dedication inscription. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19451
    [UNID] K.17843 — overlap: 23 ngrams, score: 0.504, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17843
    [UNID] K.22147 — overlap: 21 ngrams, score: 0.597, lines: 5
           desc: Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.22147
    [UNID] K.18829 — overlap: 19 ngrams, score: 0.576, lines: 8
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18829
    [UNID] K.14316 — overlap: 17 ngrams, score: 0.547, lines: 8
           desc: Fragment of a clay tablet; from middle. explanatory list of 
           view: https://www.ebl.lmu.de/library/K.14316
    [UNID] K.15130 — overlap: 14 ngrams, score: 0.787, lines: 5
           desc: Fragment of a clay tablet; from middle. vocabulary ?, 4 line
           view: https://www.ebl.lmu.de/library/K.15130
    [UNID] K.21342 — overlap: 14 ngrams, score: 0.544, lines: 4
           desc: Colophon? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21342
    [UNID] K.19156 — overlap: 13 ngrams, score: 0.564, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19156
    [UNID] BM.39125 — overlap: 13 ngrams, score: 0.519, lines: 5
           desc: Bilingual incantation.
           view: https://www.ebl.lmu.de/library/BM.39125
    [UNID] K.22632 — overlap: 12 ngrams, score: 1.000, lines: 5
           view: https://www.ebl.lmu.de/library/K.22632
    [UNID] K.19288 — overlap: 12 ngrams, score: 0.580, lines: 6
           desc: Neo-Assyrian legal, conveyance.
           view: https://www.ebl.lmu.de/library/K.19288
    [UNID] K.19422 — overlap: 11 ngrams, score: 0.886, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19422
    ... and 21 more

------------------------------------------------------------------------
  GAP: Tablet VIII, line 250
------------------------------------------------------------------------
  Context before gap:
    [ ... uktal]lim?
    niphu [ ... ]
    šū [ ... ]
    (EN: He himself […])
  >>> 1 LINE(S) MISSING <<<

  Candidate fragments by tablet (36 for Tablet VIII):

    [UNID] K.21645 — overlap: 30 ngrams, score: 0.584, lines: 4
           desc: Late Babylonian. Literary/religious?
           view: https://www.ebl.lmu.de/library/K.21645
    [other] Sm.1215 — overlap: 25 ngrams, score: 0.608, lines: 5
           desc: Fragment of a clay tablet, 5 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/Sm.1215
    [UNID] K.15057 — overlap: 24 ngrams, score: 0.562, lines: 9
           desc: Fragment of a clay tablet; from right side. letter, 7 lines 
           view: https://www.ebl.lmu.de/library/K.15057
    [UNID] K.19451 — overlap: 23 ngrams, score: 0.566, lines: 5
           desc: Royal dedication inscription. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19451
    [UNID] K.17843 — overlap: 23 ngrams, score: 0.504, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17843
    [UNID] K.22147 — overlap: 21 ngrams, score: 0.597, lines: 5
           desc: Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.22147
    [UNID] K.18829 — overlap: 19 ngrams, score: 0.576, lines: 8
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18829
    [UNID] K.14316 — overlap: 17 ngrams, score: 0.547, lines: 8
           desc: Fragment of a clay tablet; from middle. explanatory list of 
           view: https://www.ebl.lmu.de/library/K.14316
    [UNID] K.15130 — overlap: 14 ngrams, score: 0.787, lines: 5
           desc: Fragment of a clay tablet; from middle. vocabulary ?, 4 line
           view: https://www.ebl.lmu.de/library/K.15130
    [UNID] K.21342 — overlap: 14 ngrams, score: 0.544, lines: 4
           desc: Colophon? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21342
    [UNID] K.19156 — overlap: 13 ngrams, score: 0.564, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19156
    [UNID] BM.39125 — overlap: 13 ngrams, score: 0.519, lines: 5
           desc: Bilingual incantation.
           view: https://www.ebl.lmu.de/library/BM.39125
    [UNID] K.22632 — overlap: 12 ngrams, score: 1.000, lines: 5
           view: https://www.ebl.lmu.de/library/K.22632
    [UNID] K.19288 — overlap: 12 ngrams, score: 0.580, lines: 6
           desc: Neo-Assyrian legal, conveyance.
           view: https://www.ebl.lmu.de/library/K.19288
    [UNID] K.19422 — overlap: 11 ngrams, score: 0.886, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19422
    ... and 21 more

------------------------------------------------------------------------
  GAP: Tablet IX, line 74
------------------------------------------------------------------------
  Context before gap:
    [ ... ] ... lulmad
    [ ... ašar pānūk]a šaknū
    [ ... lu]lmad
    (EN: [… let me] learn [of your journey.]')
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    h[arrān] ūta-napišti abīya ... [ ... ]
    ša izzizū-ma ina puhur i[lī balāṭa išʾû]
    mūta u balāṭa [ ... ]
    (EN: ‘[I am seeking] the [road] of my forefather, Ūta-napišti.)

  Candidate fragments by tablet (15 for Tablet IX):

    [UNID] K.18529 — overlap: 18 ngrams, score: 0.534, lines: 7
           desc: Prayer? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18529
    [UNID] BM.42953 — overlap: 16 ngrams, score: 0.589, lines: 6
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.42953
    [UNID] K.23014 — overlap: 14 ngrams, score: 0.714, lines: 3
           view: https://www.ebl.lmu.de/library/K.23014
    [UNID] K.7533 — overlap: 14 ngrams, score: 0.513, lines: 5
           desc: Fragment of a clay tablet, 4 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.7533
    [UNID] K.18561 — overlap: 11 ngrams, score: 0.683, lines: 4
           desc: Ashurbanipal colophon. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18561
    [UNID] K.10258 — overlap: 11 ngrams, score: 0.585, lines: 4
           desc: Fragment of a clay tablet, 4 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.10258
    [UNID] Rm-IV.631 — overlap: 9 ngrams, score: 0.667, lines: 3
           view: https://www.ebl.lmu.de/library/Rm-IV.631
    [UNID] 1880,0617.2697 — overlap: 9 ngrams, score: 0.575, lines: 4
           view: https://www.ebl.lmu.de/library/1880,0617.2697
    [UNID] K.21700 — overlap: 8 ngrams, score: 0.629, lines: 3
           desc: Marked, K. Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21700
    [UNID] K.22137 — overlap: 8 ngrams, score: 0.550, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.22137
    [UNID] K.21278 — overlap: 7 ngrams, score: 0.538, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21278
    [UNID] K.17581 — overlap: 7 ngrams, score: 0.526, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17581
    [UNID] Sm.1774 — overlap: 5 ngrams, score: 1.000, lines: 3
           desc: Fragment of a clay tablet, 3 characters, Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/Sm.1774
    [UNID] K.16229 — overlap: 5 ngrams, score: 1.000, lines: 7
           desc: Fragment of a clay tablet; religious or explanatory. 3 lines
           view: https://www.ebl.lmu.de/library/K.16229
    [UNID] K.22945 — overlap: 5 ngrams, score: 0.550, lines: 2
           view: https://www.ebl.lmu.de/library/K.22945

------------------------------------------------------------------------
  GAP: Tablet IX, line 88
------------------------------------------------------------------------
  Context before gap:
    ana ereb š[amši ... ]
    ana ereb š[amši ... ]
    ušēṣû [ ... ]
    (EN: they sent forth […])
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    attā k[īkī ... ]
    terr[ub ... ]
    ... [ ... ]
    (EN: and you, how [will you …?])

  Candidate fragments by tablet (15 for Tablet IX):

    [UNID] K.18529 — overlap: 18 ngrams, score: 0.534, lines: 7
           desc: Prayer? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18529
    [UNID] BM.42953 — overlap: 16 ngrams, score: 0.589, lines: 6
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.42953
    [UNID] K.23014 — overlap: 14 ngrams, score: 0.714, lines: 3
           view: https://www.ebl.lmu.de/library/K.23014
    [UNID] K.7533 — overlap: 14 ngrams, score: 0.513, lines: 5
           desc: Fragment of a clay tablet, 4 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.7533
    [UNID] K.18561 — overlap: 11 ngrams, score: 0.683, lines: 4
           desc: Ashurbanipal colophon. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18561
    [UNID] K.10258 — overlap: 11 ngrams, score: 0.585, lines: 4
           desc: Fragment of a clay tablet, 4 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.10258
    [UNID] Rm-IV.631 — overlap: 9 ngrams, score: 0.667, lines: 3
           view: https://www.ebl.lmu.de/library/Rm-IV.631
    [UNID] 1880,0617.2697 — overlap: 9 ngrams, score: 0.575, lines: 4
           view: https://www.ebl.lmu.de/library/1880,0617.2697
    [UNID] K.21700 — overlap: 8 ngrams, score: 0.629, lines: 3
           desc: Marked, K. Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21700
    [UNID] K.22137 — overlap: 8 ngrams, score: 0.550, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.22137
    [UNID] K.21278 — overlap: 7 ngrams, score: 0.538, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21278
    [UNID] K.17581 — overlap: 7 ngrams, score: 0.526, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17581
    [UNID] Sm.1774 — overlap: 5 ngrams, score: 1.000, lines: 3
           desc: Fragment of a clay tablet, 3 characters, Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/Sm.1774
    [UNID] K.16229 — overlap: 5 ngrams, score: 1.000, lines: 7
           desc: Fragment of a clay tablet; religious or explanatory. 3 lines
           view: https://www.ebl.lmu.de/library/K.16229
    [UNID] K.22945 — overlap: 5 ngrams, score: 0.550, lines: 2
           view: https://www.ebl.lmu.de/library/K.22945

------------------------------------------------------------------------
  GAP: Tablet IX, lines 91–93 (3 lines)
------------------------------------------------------------------------
  Context before gap:
    ... [ ... ]
    attā k[īkī ... ]
    terr[ub ... ]
    (EN: Will you go [in …?]')
  >>> 3 LINE(S) MISSING <<<
  Context after gap:
    ina nis[sati ... ]
    ina šarbi u ṣ[ēti qummû pānūa]
    ina tānēhi [ ... ]
    (EN: ‘Through sorrow […;])

  Candidate fragments by tablet (15 for Tablet IX):

    [UNID] K.18529 — overlap: 18 ngrams, score: 0.534, lines: 7
           desc: Prayer? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18529
    [UNID] BM.42953 — overlap: 16 ngrams, score: 0.589, lines: 6
           desc: Astronomical.
           view: https://www.ebl.lmu.de/library/BM.42953
    [UNID] K.23014 — overlap: 14 ngrams, score: 0.714, lines: 3
           view: https://www.ebl.lmu.de/library/K.23014
    [UNID] K.7533 — overlap: 14 ngrams, score: 0.513, lines: 5
           desc: Fragment of a clay tablet, 4 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.7533
    [UNID] K.18561 — overlap: 11 ngrams, score: 0.683, lines: 4
           desc: Ashurbanipal colophon. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18561
    [UNID] K.10258 — overlap: 11 ngrams, score: 0.585, lines: 4
           desc: Fragment of a clay tablet, 4 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.10258
    [UNID] Rm-IV.631 — overlap: 9 ngrams, score: 0.667, lines: 3
           view: https://www.ebl.lmu.de/library/Rm-IV.631
    [UNID] 1880,0617.2697 — overlap: 9 ngrams, score: 0.575, lines: 4
           view: https://www.ebl.lmu.de/library/1880,0617.2697
    [UNID] K.21700 — overlap: 8 ngrams, score: 0.629, lines: 3
           desc: Marked, K. Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21700
    [UNID] K.22137 — overlap: 8 ngrams, score: 0.550, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.22137
    [UNID] K.21278 — overlap: 7 ngrams, score: 0.538, lines: 4
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21278
    [UNID] K.17581 — overlap: 7 ngrams, score: 0.526, lines: 5
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17581
    [UNID] Sm.1774 — overlap: 5 ngrams, score: 1.000, lines: 3
           desc: Fragment of a clay tablet, 3 characters, Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/Sm.1774
    [UNID] K.16229 — overlap: 5 ngrams, score: 1.000, lines: 7
           desc: Fragment of a clay tablet; religious or explanatory. 3 lines
           view: https://www.ebl.lmu.de/library/K.16229
    [UNID] K.22945 — overlap: 5 ngrams, score: 0.550, lines: 2
           view: https://www.ebl.lmu.de/library/K.22945

------------------------------------------------------------------------
  GAP: Tablet X, line 23
------------------------------------------------------------------------
  Context before gap:
    sābītu minâ tāmurī[nnī-ma tēdilī b]ābki!
    bābki tēdil[ī-ma tētelî ana ū]ri
    amahhaṣ d[alta sikkūra ašeb]ber
    (EN: I shall strike the door, I shall [break the bolt.])
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    [ ... i]na ṣēri
    [sābītu ana šâ]šū-[ma izakkara ana gilg]āmeš
    [ ... ] ... [ ... ēd]il bābī
    (EN: […] in the wild.’)

  Candidate fragments by tablet (75 for Tablet X):

    [UNID] K.19276 — overlap: 57 ngrams, score: 0.540, lines: 13
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19276
    [UNID] BM.98741 — overlap: 50 ngrams, score: 0.567, lines: 11
           desc: Fragment of a clay tablet, 2 columns of inscription, Neo-Ass
           view: https://www.ebl.lmu.de/library/BM.98741
    [UNID] BM.44306 — overlap: 46 ngrams, score: 0.516, lines: 10
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.44306
    [UNID] K.19851 — overlap: 30 ngrams, score: 0.569, lines: 6
           desc: Bilingual Eršaḫunga, Maul p. 181-182*. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19851
    [UNID] 2024,6004.105 — overlap: 28 ngrams, score: 0.508, lines: 7
           view: https://www.ebl.lmu.de/library/2024,6004.105
    [UNID] K.17666 — overlap: 26 ngrams, score: 0.575, lines: 5
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17666
    [UNID] K.19889 — overlap: 26 ngrams, score: 0.509, lines: 8
           desc: Letter? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19889
    [UNID] K.18356 — overlap: 25 ngrams, score: 0.580, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18356
    [UNID] K.20132 — overlap: 25 ngrams, score: 0.523, lines: 4
           desc: Medical. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20132
    [UNID] K.19500 — overlap: 23 ngrams, score: 0.909, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19500
    [UNID] BM.33030 — overlap: 23 ngrams, score: 0.545, lines: 6
           desc: Religious.
           view: https://www.ebl.lmu.de/library/BM.33030
    [UNID] K.22111 — overlap: 22 ngrams, score: 0.572, lines: 4
           desc: Ashurbanipal prism fragment, dup. VAB VII p. 2 6-9. Neo-Assy
           view: https://www.ebl.lmu.de/library/K.22111
    [UNID] N.2668 — overlap: 21 ngrams, score: 0.589, lines: 6
           desc: Lexical; 5 lines
           view: https://www.ebl.lmu.de/library/N.2668
    [UNID] BM.132558 — overlap: 21 ngrams, score: 0.542, lines: 3
           view: https://www.ebl.lmu.de/library/BM.132558
    [UNID] K.22968 — overlap: 20 ngrams, score: 0.768, lines: 4
           view: https://www.ebl.lmu.de/library/K.22968
    ... and 60 more

------------------------------------------------------------------------
  GAP: Tablet X, line 195
------------------------------------------------------------------------
  Context before gap:
    anaṭṭalam-ma u[l yāʾu amēlu?]
    anaṭṭalam-ma [ ... ]
    [ ... y]âsi ... [ ... ]
    (EN: […] me […]’)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    ul yāʾu [ ... ]
    ušarpadu [ ... ]
    malāhu [ ... ]
    (EN: ‘No [man] of mine […,])

  Candidate fragments by tablet (75 for Tablet X):

    [UNID] K.19276 — overlap: 57 ngrams, score: 0.540, lines: 13
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19276
    [UNID] BM.98741 — overlap: 50 ngrams, score: 0.567, lines: 11
           desc: Fragment of a clay tablet, 2 columns of inscription, Neo-Ass
           view: https://www.ebl.lmu.de/library/BM.98741
    [UNID] BM.44306 — overlap: 46 ngrams, score: 0.516, lines: 10
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.44306
    [UNID] K.19851 — overlap: 30 ngrams, score: 0.569, lines: 6
           desc: Bilingual Eršaḫunga, Maul p. 181-182*. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19851
    [UNID] 2024,6004.105 — overlap: 28 ngrams, score: 0.508, lines: 7
           view: https://www.ebl.lmu.de/library/2024,6004.105
    [UNID] K.17666 — overlap: 26 ngrams, score: 0.575, lines: 5
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17666
    [UNID] K.19889 — overlap: 26 ngrams, score: 0.509, lines: 8
           desc: Letter? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19889
    [UNID] K.18356 — overlap: 25 ngrams, score: 0.580, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18356
    [UNID] K.20132 — overlap: 25 ngrams, score: 0.523, lines: 4
           desc: Medical. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20132
    [UNID] K.19500 — overlap: 23 ngrams, score: 0.909, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19500
    [UNID] BM.33030 — overlap: 23 ngrams, score: 0.545, lines: 6
           desc: Religious.
           view: https://www.ebl.lmu.de/library/BM.33030
    [UNID] K.22111 — overlap: 22 ngrams, score: 0.572, lines: 4
           desc: Ashurbanipal prism fragment, dup. VAB VII p. 2 6-9. Neo-Assy
           view: https://www.ebl.lmu.de/library/K.22111
    [UNID] N.2668 — overlap: 21 ngrams, score: 0.589, lines: 6
           desc: Lexical; 5 lines
           view: https://www.ebl.lmu.de/library/N.2668
    [UNID] BM.132558 — overlap: 21 ngrams, score: 0.542, lines: 3
           view: https://www.ebl.lmu.de/library/BM.132558
    [UNID] K.22968 — overlap: 20 ngrams, score: 0.768, lines: 4
           view: https://www.ebl.lmu.de/library/K.22968
    ... and 60 more

------------------------------------------------------------------------
  GAP: Tablet X, line 202
------------------------------------------------------------------------
  Context before gap:
    amēlu ša ana[ṭṭala ul ... ]
    ša anaṭṭala ul ... [ ... ]
    pīqā-mâ ṣēru ... [ ... ]
    (EN: maybe the wilderness […])
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    u[r]na [ ... ] ... [ ... ]
    gilgāmeš ana kāri i[ṭhe ... ]
    ušērid-ma ... [ ... ]
    (EN: the pine … […]')

  Candidate fragments by tablet (75 for Tablet X):

    [UNID] K.19276 — overlap: 57 ngrams, score: 0.540, lines: 13
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19276
    [UNID] BM.98741 — overlap: 50 ngrams, score: 0.567, lines: 11
           desc: Fragment of a clay tablet, 2 columns of inscription, Neo-Ass
           view: https://www.ebl.lmu.de/library/BM.98741
    [UNID] BM.44306 — overlap: 46 ngrams, score: 0.516, lines: 10
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.44306
    [UNID] K.19851 — overlap: 30 ngrams, score: 0.569, lines: 6
           desc: Bilingual Eršaḫunga, Maul p. 181-182*. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19851
    [UNID] 2024,6004.105 — overlap: 28 ngrams, score: 0.508, lines: 7
           view: https://www.ebl.lmu.de/library/2024,6004.105
    [UNID] K.17666 — overlap: 26 ngrams, score: 0.575, lines: 5
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17666
    [UNID] K.19889 — overlap: 26 ngrams, score: 0.509, lines: 8
           desc: Letter? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19889
    [UNID] K.18356 — overlap: 25 ngrams, score: 0.580, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18356
    [UNID] K.20132 — overlap: 25 ngrams, score: 0.523, lines: 4
           desc: Medical. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20132
    [UNID] K.19500 — overlap: 23 ngrams, score: 0.909, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19500
    [UNID] BM.33030 — overlap: 23 ngrams, score: 0.545, lines: 6
           desc: Religious.
           view: https://www.ebl.lmu.de/library/BM.33030
    [UNID] K.22111 — overlap: 22 ngrams, score: 0.572, lines: 4
           desc: Ashurbanipal prism fragment, dup. VAB VII p. 2 6-9. Neo-Assy
           view: https://www.ebl.lmu.de/library/K.22111
    [UNID] N.2668 — overlap: 21 ngrams, score: 0.589, lines: 6
           desc: Lexical; 5 lines
           view: https://www.ebl.lmu.de/library/N.2668
    [UNID] BM.132558 — overlap: 21 ngrams, score: 0.542, lines: 3
           view: https://www.ebl.lmu.de/library/BM.132558
    [UNID] K.22968 — overlap: 20 ngrams, score: 0.768, lines: 4
           view: https://www.ebl.lmu.de/library/K.22968
    ... and 60 more

------------------------------------------------------------------------
  GAP: Tablet X, line 211
------------------------------------------------------------------------
  Context before gap:
    libluṭ ūta-napišti mār ubar-t[utu ( ... ) ]
    [ ... ] ... arki abūbi ša ana ... [ ... ]
    abūbu mīnâ ana ... [ ... ]
    (EN: the Deluge, what for … […?])
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    [ūta-napišti a]na šâšū-m[a izakk]ara an[a gilgāmeš]
    [ammīni aklā] lē[tā]ka qud[dudū pānūka]
    [l]u[mm]un li[bb]a[ka q]atû [zīmūka]
    (EN: [Ūta-napišti spoke] to him, to [Gilgameš:])

  Candidate fragments by tablet (75 for Tablet X):

    [UNID] K.19276 — overlap: 57 ngrams, score: 0.540, lines: 13
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19276
    [UNID] BM.98741 — overlap: 50 ngrams, score: 0.567, lines: 11
           desc: Fragment of a clay tablet, 2 columns of inscription, Neo-Ass
           view: https://www.ebl.lmu.de/library/BM.98741
    [UNID] BM.44306 — overlap: 46 ngrams, score: 0.516, lines: 10
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.44306
    [UNID] K.19851 — overlap: 30 ngrams, score: 0.569, lines: 6
           desc: Bilingual Eršaḫunga, Maul p. 181-182*. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19851
    [UNID] 2024,6004.105 — overlap: 28 ngrams, score: 0.508, lines: 7
           view: https://www.ebl.lmu.de/library/2024,6004.105
    [UNID] K.17666 — overlap: 26 ngrams, score: 0.575, lines: 5
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17666
    [UNID] K.19889 — overlap: 26 ngrams, score: 0.509, lines: 8
           desc: Letter? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19889
    [UNID] K.18356 — overlap: 25 ngrams, score: 0.580, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18356
    [UNID] K.20132 — overlap: 25 ngrams, score: 0.523, lines: 4
           desc: Medical. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20132
    [UNID] K.19500 — overlap: 23 ngrams, score: 0.909, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19500
    [UNID] BM.33030 — overlap: 23 ngrams, score: 0.545, lines: 6
           desc: Religious.
           view: https://www.ebl.lmu.de/library/BM.33030
    [UNID] K.22111 — overlap: 22 ngrams, score: 0.572, lines: 4
           desc: Ashurbanipal prism fragment, dup. VAB VII p. 2 6-9. Neo-Assy
           view: https://www.ebl.lmu.de/library/K.22111
    [UNID] N.2668 — overlap: 21 ngrams, score: 0.589, lines: 6
           desc: Lexical; 5 lines
           view: https://www.ebl.lmu.de/library/N.2668
    [UNID] BM.132558 — overlap: 21 ngrams, score: 0.542, lines: 3
           view: https://www.ebl.lmu.de/library/BM.132558
    [UNID] K.22968 — overlap: 20 ngrams, score: 0.768, lines: 4
           view: https://www.ebl.lmu.de/library/K.22968
    ... and 60 more

------------------------------------------------------------------------
  GAP: Tablet X, line 280
------------------------------------------------------------------------
  Context before gap:
    amāt milki lā īš[û ... ]
    īši rēšīšu gi[lgāmeš ... ]
    [ ... ] ... bēlšunu mala š[a ... ]
    (EN: [ who is ] their master, as many as …?)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    [ ... ] sîn u il[ū mušīti? ... ]
    [ina] mūši sîn illak [ ... ]
    [dal]pū-ma ilū [ ... ]
    (EN: […] the moon and the gods [of the night …])

  Candidate fragments by tablet (75 for Tablet X):

    [UNID] K.19276 — overlap: 57 ngrams, score: 0.540, lines: 13
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19276
    [UNID] BM.98741 — overlap: 50 ngrams, score: 0.567, lines: 11
           desc: Fragment of a clay tablet, 2 columns of inscription, Neo-Ass
           view: https://www.ebl.lmu.de/library/BM.98741
    [UNID] BM.44306 — overlap: 46 ngrams, score: 0.516, lines: 10
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.44306
    [UNID] K.19851 — overlap: 30 ngrams, score: 0.569, lines: 6
           desc: Bilingual Eršaḫunga, Maul p. 181-182*. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19851
    [UNID] 2024,6004.105 — overlap: 28 ngrams, score: 0.508, lines: 7
           view: https://www.ebl.lmu.de/library/2024,6004.105
    [UNID] K.17666 — overlap: 26 ngrams, score: 0.575, lines: 5
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17666
    [UNID] K.19889 — overlap: 26 ngrams, score: 0.509, lines: 8
           desc: Letter? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19889
    [UNID] K.18356 — overlap: 25 ngrams, score: 0.580, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18356
    [UNID] K.20132 — overlap: 25 ngrams, score: 0.523, lines: 4
           desc: Medical. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20132
    [UNID] K.19500 — overlap: 23 ngrams, score: 0.909, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19500
    [UNID] BM.33030 — overlap: 23 ngrams, score: 0.545, lines: 6
           desc: Religious.
           view: https://www.ebl.lmu.de/library/BM.33030
    [UNID] K.22111 — overlap: 22 ngrams, score: 0.572, lines: 4
           desc: Ashurbanipal prism fragment, dup. VAB VII p. 2 6-9. Neo-Assy
           view: https://www.ebl.lmu.de/library/K.22111
    [UNID] N.2668 — overlap: 21 ngrams, score: 0.589, lines: 6
           desc: Lexical; 5 lines
           view: https://www.ebl.lmu.de/library/N.2668
    [UNID] BM.132558 — overlap: 21 ngrams, score: 0.542, lines: 3
           view: https://www.ebl.lmu.de/library/BM.132558
    [UNID] K.22968 — overlap: 20 ngrams, score: 0.768, lines: 4
           view: https://www.ebl.lmu.de/library/K.22968
    ... and 60 more

------------------------------------------------------------------------
  GAP: Tablet X, lines 294–292 (2 lines)
------------------------------------------------------------------------
  Context before gap:
    ana ... [ ... ] ... īpuš ... [ ... ]
    [ ... ] ana qīšti ... [ ... ]
    [ ... ] inamdû [ ... ]
    (EN: […] they will throw down […]’)
  >>> 2 LINE(S) MISSING <<<
  Context after gap:
    [ ... k]aršīšu
    [ ... ] ... zānina
    [ ... ] ... amēlūta
    (EN: ‘[…] his heart,)

  Candidate fragments by tablet (75 for Tablet X):

    [UNID] K.19276 — overlap: 57 ngrams, score: 0.540, lines: 13
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19276
    [UNID] BM.98741 — overlap: 50 ngrams, score: 0.567, lines: 11
           desc: Fragment of a clay tablet, 2 columns of inscription, Neo-Ass
           view: https://www.ebl.lmu.de/library/BM.98741
    [UNID] BM.44306 — overlap: 46 ngrams, score: 0.516, lines: 10
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.44306
    [UNID] K.19851 — overlap: 30 ngrams, score: 0.569, lines: 6
           desc: Bilingual Eršaḫunga, Maul p. 181-182*. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19851
    [UNID] 2024,6004.105 — overlap: 28 ngrams, score: 0.508, lines: 7
           view: https://www.ebl.lmu.de/library/2024,6004.105
    [UNID] K.17666 — overlap: 26 ngrams, score: 0.575, lines: 5
           desc: Literary/religious. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17666
    [UNID] K.19889 — overlap: 26 ngrams, score: 0.509, lines: 8
           desc: Letter? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19889
    [UNID] K.18356 — overlap: 25 ngrams, score: 0.580, lines: 6
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.18356
    [UNID] K.20132 — overlap: 25 ngrams, score: 0.523, lines: 4
           desc: Medical. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20132
    [UNID] K.19500 — overlap: 23 ngrams, score: 0.909, lines: 7
           desc: Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.19500
    [UNID] BM.33030 — overlap: 23 ngrams, score: 0.545, lines: 6
           desc: Religious.
           view: https://www.ebl.lmu.de/library/BM.33030
    [UNID] K.22111 — overlap: 22 ngrams, score: 0.572, lines: 4
           desc: Ashurbanipal prism fragment, dup. VAB VII p. 2 6-9. Neo-Assy
           view: https://www.ebl.lmu.de/library/K.22111
    [UNID] N.2668 — overlap: 21 ngrams, score: 0.589, lines: 6
           desc: Lexical; 5 lines
           view: https://www.ebl.lmu.de/library/N.2668
    [UNID] BM.132558 — overlap: 21 ngrams, score: 0.542, lines: 3
           view: https://www.ebl.lmu.de/library/BM.132558
    [UNID] K.22968 — overlap: 20 ngrams, score: 0.768, lines: 4
           view: https://www.ebl.lmu.de/library/K.22968
    ... and 60 more

------------------------------------------------------------------------
  GAP: Tablet XI, line 74
------------------------------------------------------------------------
  Context before gap:
    ašgiš immērī ūmišam-ma
    sīrīša kurunna šamna u karāna
    ummānī-ma aṭhud[a?] kīma mê nārim-ma
    (EN: I lavished  on my workforce like the waters of a river)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    isinna ippušū kī ūmī akītim-ma
    šamš[u i]na napāhi ana piššati qātī addi
    [lā]m šamši rabê eleppu gamrat
    (EN: They were celebrating as on the feast-days of the New Year itself!)

  Candidate fragments by tablet (214 for Tablet XI):

    [UNID] BM.47977 — overlap: 62 ngrams, score: 0.514, lines: 14
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.47977
    [UNID] 1881,0727.95 — overlap: 62 ngrams, score: 0.512, lines: 7
           desc: Fragment of a clay tablet, 7 lines of inscription, Late Baby
           view: https://www.ebl.lmu.de/library/1881,0727.95
    [UNID] K.7270 — overlap: 57 ngrams, score: 0.618, lines: 5
           desc: Fragment of a clay tablet, 5 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.7270
    [UNID] BM.38900 — overlap: 51 ngrams, score: 0.544, lines: 25
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.38900
    [other] K.12042 — overlap: 48 ngrams, score: 0.679, lines: 6
           desc: Fragment of a clay tablet, 4 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.12042
    [UNID] Sm.2094 — overlap: 46 ngrams, score: 0.642, lines: 8
           desc: Fragment of a clay cylinder, 7 lines of inscription, Neo-Ass
           view: https://www.ebl.lmu.de/library/Sm.2094
    [other] 1891,0509.54 — overlap: 45 ngrams, score: 0.656, lines: 8
           desc: Fragment of a clay tablet, 6 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/1891,0509.54
    [UNID] Sm.464 — overlap: 45 ngrams, score: 0.541, lines: 4
           desc: Fragment of a clay tablet, report, 21 + 4 lines of inscripti
           view: https://www.ebl.lmu.de/library/Sm.464
    [UNID] K.17554 — overlap: 44 ngrams, score: 0.532, lines: 10
           desc: Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17554
    [UNID] K.15976 — overlap: 41 ngrams, score: 0.591, lines: 9
           desc: Fragment of a clay tablet; prayers or incantations. 6 lines 
           view: https://www.ebl.lmu.de/library/K.15976
    [UNID] K.15993 — overlap: 41 ngrams, score: 0.574, lines: 8
           desc: Fragment of a clay tablet; in sections. religious. 5 lines o
           view: https://www.ebl.lmu.de/library/K.15993
    [UNID] K.21117 — overlap: 40 ngrams, score: 0.590, lines: 5
           desc: Literary? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21117
    [other] SU-1951.18.A — overlap: 39 ngrams, score: 0.582, lines: 10
           view: https://www.ebl.lmu.de/library/SU-1951.18.A
    [UNID] K.15969 — overlap: 39 ngrams, score: 0.572, lines: 9
           desc: Fragment of a clay tablet; prayers or incantations refers to
           view: https://www.ebl.lmu.de/library/K.15969
    [UNID] ND.5513 — overlap: 39 ngrams, score: 0.500, lines: 15
           view: https://www.ebl.lmu.de/library/ND.5513
    ... and 199 more

------------------------------------------------------------------------
  GAP: Tablet XI, line 286
------------------------------------------------------------------------
  Context before gap:
    šammu šū kīma eddett[i šikinšu š]ak[i]n
    sihilšu kīma amurdinnim-ma usa[hhal qātīk]a?
    šumma šamma šâšu ikaššadā qātāka
    (EN: If you can gain possession of that plant,)
  >>> 1 LINE(S) MISSING <<<
  Context after gap:
    gilgāmeš annīta ina šemêšu
    ipti r[āṭa ... ]
    urakkis abnī kabtūt[i ina šēpīšu]
    (EN: When Gilgameš heard this,)

  Candidate fragments by tablet (214 for Tablet XI):

    [UNID] BM.47977 — overlap: 62 ngrams, score: 0.514, lines: 14
           desc: Incantation.
           view: https://www.ebl.lmu.de/library/BM.47977
    [UNID] 1881,0727.95 — overlap: 62 ngrams, score: 0.512, lines: 7
           desc: Fragment of a clay tablet, 7 lines of inscription, Late Baby
           view: https://www.ebl.lmu.de/library/1881,0727.95
    [UNID] K.7270 — overlap: 57 ngrams, score: 0.618, lines: 5
           desc: Fragment of a clay tablet, 5 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.7270
    [UNID] BM.38900 — overlap: 51 ngrams, score: 0.544, lines: 25
           desc: Unidentified.
           view: https://www.ebl.lmu.de/library/BM.38900
    [other] K.12042 — overlap: 48 ngrams, score: 0.679, lines: 6
           desc: Fragment of a clay tablet, 4 lines of inscription. Neo-Assyr
           view: https://www.ebl.lmu.de/library/K.12042
    [UNID] Sm.2094 — overlap: 46 ngrams, score: 0.642, lines: 8
           desc: Fragment of a clay cylinder, 7 lines of inscription, Neo-Ass
           view: https://www.ebl.lmu.de/library/Sm.2094
    [other] 1891,0509.54 — overlap: 45 ngrams, score: 0.656, lines: 8
           desc: Fragment of a clay tablet, 6 lines of inscription, Neo-Assyr
           view: https://www.ebl.lmu.de/library/1891,0509.54
    [UNID] Sm.464 — overlap: 45 ngrams, score: 0.541, lines: 4
           desc: Fragment of a clay tablet, report, 21 + 4 lines of inscripti
           view: https://www.ebl.lmu.de/library/Sm.464
    [UNID] K.17554 — overlap: 44 ngrams, score: 0.532, lines: 10
           desc: Omens? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.17554
    [UNID] K.15976 — overlap: 41 ngrams, score: 0.591, lines: 9
           desc: Fragment of a clay tablet; prayers or incantations. 6 lines 
           view: https://www.ebl.lmu.de/library/K.15976
    [UNID] K.15993 — overlap: 41 ngrams, score: 0.574, lines: 8
           desc: Fragment of a clay tablet; in sections. religious. 5 lines o
           view: https://www.ebl.lmu.de/library/K.15993
    [UNID] K.21117 — overlap: 40 ngrams, score: 0.590, lines: 5
           desc: Literary? Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.21117
    [other] SU-1951.18.A — overlap: 39 ngrams, score: 0.582, lines: 10
           view: https://www.ebl.lmu.de/library/SU-1951.18.A
    [UNID] K.15969 — overlap: 39 ngrams, score: 0.572, lines: 9
           desc: Fragment of a clay tablet; prayers or incantations refers to
           view: https://www.ebl.lmu.de/library/K.15969
    [UNID] ND.5513 — overlap: 39 ngrams, score: 0.500, lines: 15
           view: https://www.ebl.lmu.de/library/ND.5513
    ... and 199 more

------------------------------------------------------------------------
  GAP: Tablet XII, lines 129–131 (3 lines)
------------------------------------------------------------------------
  Context before gap:
    [ ... tāmur ātamar]
    kī šurinni damqi tub[qa] a[hi]z
    kī ... [ ... ] ...
    (EN: like …’)
  >>> 3 LINE(S) MISSING <<<
  Context after gap:
    š[a ... tāmur ātamar]
    a[na? ... ]
    š[a ... tāmur ātamar]
    (EN: ‘[Did you see] the one [who ... ?’ ‘I saw (him).])

  Candidate fragments by tablet (6 for Tablet XII):

    [UNID] IM.135445 — overlap: 19 ngrams, score: 0.514, lines: 4
           view: https://www.ebl.lmu.de/library/IM.135445
    [UNID] K.20116 — overlap: 12 ngrams, score: 0.648, lines: 11
           desc: Library text. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20116
    [UNID] K.22220 — overlap: 12 ngrams, score: 0.617, lines: 5
           desc: Fragment of a clay tablet.
           view: https://www.ebl.lmu.de/library/K.22220
    [UNID] K.15611 — overlap: 10 ngrams, score: 0.533, lines: 4
           desc: Fragment of a clay tablet; letter. 4 lines of inscription, N
           view: https://www.ebl.lmu.de/library/K.15611
    [UNID] Sp.706 — overlap: 7 ngrams, score: 0.600, lines: 3
           view: https://www.ebl.lmu.de/library/Sp.706
    [UNID] K.20797 — overlap: 6 ngrams, score: 1.000, lines: 14
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20797

------------------------------------------------------------------------
  GAP: Tablet XII, lines 136–137 (2 lines)
------------------------------------------------------------------------
  Context before gap:
    a[na? ... ]
    š[a ... tāmur ātamar]
    a[na? ... ]
    (EN: To  […]’)
  >>> 2 LINE(S) MISSING <<<
  Context after gap:
    ša ina tarkulli mahṣu tāmur ā[tamar]
    lūman ana ummī[šu u] ab[īš]u ina nasīh sikkāti [itt]analla[k]
    ša mūt ilīš[u imūtu t]āmur ātama[r]
    (EN: ‘Did you see the one who was struck by a mooring-pole?’ ‘I [saw (him).])

  Candidate fragments by tablet (6 for Tablet XII):

    [UNID] IM.135445 — overlap: 19 ngrams, score: 0.514, lines: 4
           view: https://www.ebl.lmu.de/library/IM.135445
    [UNID] K.20116 — overlap: 12 ngrams, score: 0.648, lines: 11
           desc: Library text. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20116
    [UNID] K.22220 — overlap: 12 ngrams, score: 0.617, lines: 5
           desc: Fragment of a clay tablet.
           view: https://www.ebl.lmu.de/library/K.22220
    [UNID] K.15611 — overlap: 10 ngrams, score: 0.533, lines: 4
           desc: Fragment of a clay tablet; letter. 4 lines of inscription, N
           view: https://www.ebl.lmu.de/library/K.15611
    [UNID] Sp.706 — overlap: 7 ngrams, score: 0.600, lines: 3
           view: https://www.ebl.lmu.de/library/Sp.706
    [UNID] K.20797 — overlap: 6 ngrams, score: 1.000, lines: 14
           desc: Marked, Rm. Uncertain. Neo-Assyrian.
           view: https://www.ebl.lmu.de/library/K.20797

========================================================================
  TOP UNIDENTIFIED LITERARY FRAGMENTS
  (Ranked by n-gram overlap before reference checks)
========================================================================

  BM.47977
    Tablet XI | overlap: 62 ngrams | score: 0.5135 | lines: 14
    Description: Incantation.
    ATF preview:
      1'. [...] x x [...]
      2'. [...]-ni-i[a? ...]
      3'. [...-d]a-a a?#-[...]
      4'. [...] x be-x [...]
      ... (10 more lines)
    View: https://www.ebl.lmu.de/library/BM.47977

  1881,0727.95
    Tablet XI | overlap: 62 ngrams | score: 0.5119 | lines: 7
    Description: Fragment of a clay tablet, 7 lines of inscription, Late Babylonian. Ri
    ATF preview:
      1'. [...] x u₂ LUGAL DINGIR-MEŠ GAL-MEŠ
      2'. [...] u₃?# {d}a-nun-na-ki EN KUR.KUR
      3'. [...] x x LUGAL mi-gi-ri-šu₂
      4'. [... UN.M]EŠ? a-pa-a-ti
      ... (3 more lines)
    View: https://www.ebl.lmu.de/library/1881,0727.95

  K.7270
    Tablet XI | overlap: 57 ngrams | score: 0.6183 | lines: 5
    Description: Fragment of a clay tablet, 5 lines of inscription. Neo-Assyrian.
    ATF preview:
      1. [(...) DINGIR-MEŠ G]AL-MEŠ šu-ut {d}[a-nim ...]
      2. [(...) DINGIR-MEŠ GA]L-MEŠ šu-ut {d}+[en-lil₂ ...]
      3. [(...) DINGIR-MEŠ GAL-M]EŠ šu-ut {d#}[e₂-a ...]
      4. [...] x al-si-k[u-nu-ši ...]
      ... (1 more lines)
    View: https://www.ebl.lmu.de/library/K.7270

  K.19276
    Tablet X | overlap: 57 ngrams | score: 0.5404 | lines: 13
    Description: Uncertain. Neo-Assyrian.
    ATF preview:
      1'. [...] x x [x x]
      2'. [... {d}GIŠ-gi]m₂-maš x [x x]
      3'. [...] TUR ša₂? [x x]
      4'. [...] MAŠ?# U₂# AŠ? [x x]
      ... (10 more lines)
    View: https://www.ebl.lmu.de/library/K.19276

  BM.38900
    Tablet XI | overlap: 51 ngrams | score: 0.5443 | lines: 25
    Description: Unidentified.
    ATF preview:
      1'. [...] x x x [...]
      2'. [...] x-MEŠ# DINGIR?#-MEŠ# x [...]
      3'. [...] ku?# {d}i₂-gi₃-gi₃# [...]
      4'. [... i]gi?/m]e?-šu₂-ma DINGIR?#-MEŠ ša₂?# [...]
      ... (21 more lines)
    View: https://www.ebl.lmu.de/library/BM.38900

  BM.98741
    Tablet X | overlap: 50 ngrams | score: 0.5670 | lines: 11
    Description: Fragment of a clay tablet, 2 columns of inscription, Neo-Assyrian.
    ATF preview:
      1'. [... i]r/s]a/i]n
      2'. [...] an/ti (u)
      3'. [...] x
      1'. (x) x KAR x [...]
      ... (7 more lines)
    View: https://www.ebl.lmu.de/library/BM.98741

  Sm.2094
    Tablet XI | overlap: 46 ngrams | score: 0.6421 | lines: 8
    Description: Fragment of a clay cylinder, 7 lines of inscription, Neo-Assyrian. Fra
    ATF preview:
      1'. [...] x [...]
      2'. [...] x a [x (x)]
      3'. [...] a-na ka-ša₂-[di]
      4'. [...] ši bi? x x x
      ... (4 more lines)
    View: https://www.ebl.lmu.de/library/Sm.2094

  K.20817
    Tablet VII | overlap: 46 ngrams | score: 0.5523 | lines: 7
    Description: Marked, 82-3-23. Late Babylonian. Akkadian love poetry.
    ATF preview:
      1'. [...] x
      1'. i-na ki-ri-im x [...]
      2'. i-mu-ra-an-ni [...]
      3'. iš-ši-qa-an-ni-m[a ...]
      ... (3 more lines)
    View: https://www.ebl.lmu.de/library/K.20817

  BM.44306
    Tablet X | overlap: 46 ngrams | score: 0.5159 | lines: 10
    Description: Incantation.
    ATF preview:
      1'. [...] aš₂#/i?#-šu-u₂
      2'. [...] u₃?# ŠID-ti
      3'. [...] x i-ba-aš₂-šu-u₂
      4'. [...] u₂#-šeb-bi-la
      ... (6 more lines)
    View: https://www.ebl.lmu.de/library/BM.44306

  Sm.464
    Tablet XI | overlap: 45 ngrams | score: 0.5411 | lines: 4
    Description: Fragment of a clay tablet, report, 21 + 4 lines of inscription, Late B
    ATF preview:
      1'. x x ša₂# taq-bu-[u₂]
      2'. ti-ba-am-ma a-na [x x]
      3'. al-kam@v-ma mim#-mu-u₂ t[a?-x (x)]
      4'. i#-pu#-uš#-ma ga-mal-[x (x)]
    View: https://www.ebl.lmu.de/library/Sm.464

  BM.40035
    Tablet VII | overlap: 45 ngrams | score: 0.5044 | lines: 5
    Description: Incantation.
    ATF preview:
      1'. [...] x l[a? ...]
      2'. [... ip]-tal-la-hu E₂# x [...]
      3'. [... š]a₂? DINGIR-MEŠ GAL-M[EŠ ...]
      4'. [... niš AN-e lu-u₂ ta-mu?-u? niš K]I-ti₃ lu-u₂ ta-[mu?-u? ...]
      ... (1 more lines)
    View: https://www.ebl.lmu.de/library/BM.40035

  K.17554
    Tablet XI | overlap: 44 ngrams | score: 0.5323 | lines: 10
    Description: Omens? Neo-Assyrian.
    ATF preview:
      1'. [...] x x
      2'. [... me?]-hu?#-u₂?# [x]
      3'. [... a?]-bu-bu [(x)]
      4'. [...] IBILA x
      ... (6 more lines)
    View: https://www.ebl.lmu.de/library/K.17554

  K.6489
    Tablet I | overlap: 42 ngrams | score: 0.5084 | lines: 9
    Description: Fragment of a clay tablet, 8 lines of inscription. Neo-Assyrian.
    ATF preview:
      1'. [...] x mul?# [...]
      2'. [...] x ab#/nab#/ad#/mul# x [...]
      3'. [... k]i?-ma te-x [...]
      4'. [...] x U₄!.30.KAM@v x [...]
      ... (5 more lines)
    View: https://www.ebl.lmu.de/library/K.6489

  K.15976
    Tablet XI | overlap: 41 ngrams | score: 0.5907 | lines: 9
    Description: Fragment of a clay tablet; prayers or incantations. 6 lines of inscrip
    ATF preview:
      1'. [...] x [...]
      2'. [... k]u? x [...]
      3'. [... DING]IR-MEŠ kur x [...]
      4'. [...] x EŠ.BAR {d}i₂-gi₃-[gi₃ ...]
      ... (5 more lines)
    View: https://www.ebl.lmu.de/library/K.15976

  K.15993
    Tablet XI | overlap: 41 ngrams | score: 0.5745 | lines: 8
    Description: Fragment of a clay tablet; in sections. religious. 5 lines of inscript
    ATF preview:
      1'. [...] x & x x [x x]
      2'. [...] x & {d}a-[num]
      3'. [...] x & {d}+en-l[il₂]
      4'. [...] x & {d}e₂-[a]
      ... (4 more lines)
    View: https://www.ebl.lmu.de/library/K.15993

  K.19450
    Tablet V | overlap: 41 ngrams | score: 0.5038 | lines: 6
    Description: Literary/religious. Neo-Assyrian.
    ATF preview:
      1'. [... l]u? x [...]
      2'. [...] u₂ x x [...]
      3'. [...] x me du n[e ...]
      1. [...] (x) ma? iš-te-ne₂-ʾ#-u₂?# [...]
      ... (2 more lines)
    View: https://www.ebl.lmu.de/library/K.19450

  BM.39420
    Tablet III | overlap: 41 ngrams | score: 0.5033 | lines: 12
    Description: Bilingual incantation.
    ATF preview:
      1. [...] u₃ {giš#}x [x x x x]
      2. [...] x-a {d}+EN a-di x [x x x]
      3. [...] {d#}UTU a-na {d}AMAR.UTU ku-r[u-ub]
      // cf. F BM.78613 r 1
      ... (10 more lines)
    View: https://www.ebl.lmu.de/library/BM.39420

  F.22
    Tablet II | overlap: 40 ngrams | score: 0.6390 | lines: 12
    ATF preview:
      1'. [...] e₂-kur?#
      2'. [...] x-di-iš
      3'. [...] x
      4'. [...] x-ri?#-di-iš#
      ... (12 more lines)
    View: https://www.ebl.lmu.de/library/F.22

  K.21117
    Tablet XI | overlap: 40 ngrams | score: 0.5904 | lines: 5
    Description: Literary? Neo-Assyrian.
    ATF preview:
      1'. [...] x-u₂ i#-[...]
      2'. [...] x u₂-še-ri-ba x [...]
      3'. [... p]a-a-šu i-p[u-šam-ma ...]
      4'. [... ul?] i?#-di a-[na-ku? ...]
      ... (1 more lines)
    View: https://www.ebl.lmu.de/library/K.21117

  K.15525
    Tablet I | overlap: 40 ngrams | score: 0.5285 | lines: 7
    Description: Fragment of a clay tablet; from middle. (?) mythological. 7 + 1 lines 
    ATF preview:
      1'. {d}x [...]
      2'. i-na-an?#-x x [...]
      3'. it-ta-na-ba-l[u? ...]
      4'. a-na e-ti-iq x [...]
      ... (3 more lines)
    View: https://www.ebl.lmu.de/library/K.15525

  K.15969
    Tablet XI | overlap: 39 ngrams | score: 0.5719 | lines: 9
    Description: Fragment of a clay tablet; prayers or incantations refers to Anu and E
    ATF preview:
      1'. k[i ...]
      2'. {d}a-n[u? ...]
      3'. AN-e DU₃?#-[uš ...]
      4'. {d}a-nu x x [...]
      ... (5 more lines)
    View: https://www.ebl.lmu.de/library/K.15969

  ND.5513
    Tablet XI | overlap: 39 ngrams | score: 0.5000 | lines: 15
    ATF preview:
      1'. [x x x x] x x [x] x bu?# [x x (x)]
      2'. [x x x] a?#-šar?# x diš?# x mul?# [x x (x)]
      3'. [x x] (x) ši# x x [x] x u₂?# [(x)] du₃?# m[a? x x (x)]
      4'. [x x] u₂# x x u₂?# hi?# [x] x x [x x (x)]
      ... (11 more lines)
    View: https://www.ebl.lmu.de/library/ND.5513

  Rm.411
    Tablet XI | overlap: 37 ngrams | score: 0.5289 | lines: 15
    Description: Fragment of a clay tablet, 11 lines of inscription, Neo-Assyrian. Port
    ATF preview:
      1'. [...] x x [...]
      2'. [...] x [...]
      3'. [...] x [...]
      4'. [... n]u? x x [...]
      ... (11 more lines)
    View: https://www.ebl.lmu.de/library/Rm.411

  K.7025
    Tablet VI | overlap: 36 ngrams | score: 0.5616 | lines: 10
    Description: Fragment of a clay tablet, 5 + 3 lines of inscription. Neo-Assyrian.
    ATF preview:
      1'. [...] x [x]
      2'. [...] x-u₂-ti
      3'. [...]-ba-ʾ
      4'. [...] x-ku ina lib₃-bi
      ... (6 more lines)
    View: https://www.ebl.lmu.de/library/K.7025

  K.15172
    Tablet I | overlap: 36 ngrams | score: 0.5467 | lines: 4
    Description: Fragment of a clay tablet; from lower edge.historical, 2 lines of insc
    ATF preview:
      1'. [...] x GAL a-šam-ša₂-[tu₄ ...]
      1. [...] x x-ka# a-na e-mu-qi₂-šu₂ it-ta-ki[l ...]
      2. [...] x x UZU-MEŠ it-t[i ...]
      3. [...] x x x x [...]
    View: https://www.ebl.lmu.de/library/K.15172

  K.20178
    Tablet I | overlap: 36 ngrams | score: 0.5324 | lines: 8
    Description: Hymn or Neo-Assyrian royal inscription.
    ATF preview:
      1'. [...] x x x x [...]
      2'. [...]-ga-li šu x [...]
      3'. [... n]ap-har ṣal-mat SA[G.DU ...]
      4'. [...] x u hur-sa-a-ni [...]
      ... (4 more lines)
    View: https://www.ebl.lmu.de/library/K.20178

  BM.39112
    Tablet XI | overlap: 36 ngrams | score: 0.5301 | lines: 19
    Description: Unidentified.
    ATF preview:
      1'. [...] x x [...]
      2'. [...]-e?#-nu# (x) ša₂-niš?# x [...]
      3'. [...] x x-nim x [...]
      4'. [...] x-mu-u₂ x (x)-lu# x [...]
      ... (15 more lines)
    View: https://www.ebl.lmu.de/library/BM.39112

  K.17302
    Tablet I | overlap: 36 ngrams | score: 0.5228 | lines: 12
    Description: Omens in large, coarse script. Neo-Assyrian.
    ATF preview:
      1'. [...] x x
      2'. [...] x ša₂ 15 kar
      3'. [...] x e₃ a
      4'. [...] x ša₂ lim
      ... (8 more lines)
    View: https://www.ebl.lmu.de/library/K.17302

  K.15069
    Tablet I | overlap: 35 ngrams | score: 0.7136 | lines: 5
    Description: Fragment of a clay tablet; from middle. historical ?, 4 lines of inscr
    ATF preview:
      1'. [...] an ki [...]
      2'. [...] {d#}a-n[um ...]
      3'. [...] {d}+en-lil₂ u {d}[e₂-a ...]
      4'. [...] e-piš tu₄?/GEŠTIN? [...]
      ... (1 more lines)
    View: https://www.ebl.lmu.de/library/K.15069

  HS.721
    Tablet I | overlap: 35 ngrams | score: 0.6321 | lines: 4
    Description: legal/administrative
    ATF preview:
      1'. [...] x# x# x# x# x# [...]
      2'. [...]-pu-šu₂ la it-tan-nu x# [...]
      3'. [...]-x#-ti u a-na {m}{d}+AG-DUMU-x#-[...]
      4'. ($___$) a-na A.MEŠ x# [...]
    View: https://www.ebl.lmu.de/library/HS.721
```
