M5 coverage development: 35/43; mean recognised symptoms 2.3
M5 coverage held-out: 61/101; mean recognised symptoms 3.1
M7 beyond pack, pack covers=True: n=61, M5 first 24, M7 first 26, M7 top3 49, in M7 initial candidates 54
M7 beyond pack, pack covers=False: n=40, M5 first 4, M7 first 10, M7 top3 20, in M7 initial candidates 27
M8 instability: >=3 of 5 agree 15/22 correct; <=2 agree 7/21 correct
M9: labels contain confirmed: n=52 M7 22 -> M9 31; not: n=49 M7 14 -> M9 15; nearest-case label alone 30
Loop vs M7: baseline first 36, gained 29, lost 4, p = 1.1e-05
Loop vs Q27: baseline first 40, gained 26, lost 5, p = 0.00019
Loop vs Nem: baseline first 41, gained 26, lost 6, p = 0.00054
Loop vs Gem: baseline first 46, gained 21, lost 6, p = 0.0059
G vs cards (top 3): gains ['R11', 'C18', 'R18', 'R24', 'R28'], losses ['R06', 'C01', 'C06', 'C26']
arm A: top3 all 20/58, real 9/30, later real 5/16
arm C: top3 all 33/58, real 13/30, later real 5/16
arm G: top3 all 34/58, real 16/30, later real 8/16
M5 coverage development: config/slicer 3/5, hardware 32/38
M5 coverage held-out: config/slicer 9/21, hardware 52/80
M5 held-out with >=3 recognised symptoms: first 12 of 55
M5 coverage test_B: 15/30; M5 first 8
M5 coverage new 71: 46/71; M5 first 20
M5 held-out with <3 recognised symptoms: first 16 of 46
Gem vs M5 first: 25/7, p = 0.0021
Nem vs M5 first: 26/13, p = 0.0533
Q27 vs M5 first: 23/11, p = 0.0576
M7 vs M5 first: 22/14, p = 0.243
Qwen2.5 32B top 3: with pack 67, without 62; 14/9
