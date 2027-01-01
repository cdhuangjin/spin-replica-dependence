# Array inventory

Array dimensions and NumPy data types in each compressed observation file. The readers in the audit directory specify axis order and the score definitions.

| File | Key | Shape | Type |
|---|---|---|---|
| analysis/annealing/observations.npz | obs | (4, 5, 128, 4, 128, 9) | int64 |
| analysis/annealing/observations.npz | train | (4, 4, 384, 9) | int64 |
| analysis/annealing/observations.npz | shares | (4, 5, 128) | int32 |
| analysis/api/g0_c2.npz | met | (64, 4096, 7) | float64 |
| analysis/api/g0_c2.npz | gibbs | (64, 128, 7) | float64 |
| analysis/api/g0_c2.npz | errors | (64, 2) | float64 |
| analysis/api/g0_c2.npz | paired_native | (64,) | int64 |
| analysis/api/g0_c2.npz | input_digest | (64,) | <U64 |
| analysis/api/g0_c2.npz | sharing | (64,) | int64 |
| analysis/api/g0_c2.npz | sharing128 | (64,) | int64 |
| analysis/api/g0_c2.npz | key_digest | (64,) | <U64 |
| analysis/api/g1_c2.npz | met | (64, 4096, 7) | float64 |
| analysis/api/g1_c2.npz | gibbs | (64, 128, 7) | float64 |
| analysis/api/g1_c2.npz | errors | (64, 2) | float64 |
| analysis/api/g1_c2.npz | paired_native | (64,) | int64 |
| analysis/api/g1_c2.npz | input_digest | (64,) | <U64 |
| analysis/api/g1_c2.npz | sharing | (64,) | int64 |
| analysis/api/g1_c2.npz | sharing128 | (64,) | int64 |
| analysis/api/g1_c2.npz | key_digest | (64,) | <U64 |
| analysis/api/g2_c2.npz | met | (64, 4096, 7) | float64 |
| analysis/api/g2_c2.npz | gibbs | (64, 128, 7) | float64 |
| analysis/api/g2_c2.npz | errors | (64, 2) | float64 |
| analysis/api/g2_c2.npz | paired_native | (64,) | int64 |
| analysis/api/g2_c2.npz | input_digest | (64,) | <U64 |
| analysis/api/g2_c2.npz | sharing | (64,) | int64 |
| analysis/api/g2_c2.npz | sharing128 | (64,) | int64 |
| analysis/api/g2_c2.npz | key_digest | (64,) | <U64 |
| analysis/api/g3_c2.npz | met | (64, 4096, 7) | float64 |
| analysis/api/g3_c2.npz | gibbs | (64, 128, 7) | float64 |
| analysis/api/g3_c2.npz | errors | (64, 2) | float64 |
| analysis/api/g3_c2.npz | paired_native | (64,) | int64 |
| analysis/api/g3_c2.npz | input_digest | (64,) | <U64 |
| analysis/api/g3_c2.npz | sharing | (64,) | int64 |
| analysis/api/g3_c2.npz | sharing128 | (64,) | int64 |
| analysis/api/g3_c2.npz | key_digest | (64,) | <U64 |
| analysis/api/g4_c2.npz | met | (64, 4096, 7) | float64 |
| analysis/api/g4_c2.npz | gibbs | (64, 128, 7) | float64 |
| analysis/api/g4_c2.npz | errors | (64, 2) | float64 |
| analysis/api/g4_c2.npz | paired_native | (64,) | int64 |
| analysis/api/g4_c2.npz | input_digest | (64,) | <U64 |
| analysis/api/g4_c2.npz | sharing | (64,) | int64 |
| analysis/api/g4_c2.npz | sharing128 | (64,) | int64 |
| analysis/api/g4_c2.npz | key_digest | (64,) | <U64 |
| analysis/api/g5_c2.npz | met | (64, 4096, 7) | float64 |
| analysis/api/g5_c2.npz | gibbs | (64, 128, 7) | float64 |
| analysis/api/g5_c2.npz | errors | (64, 2) | float64 |
| analysis/api/g5_c2.npz | paired_native | (64,) | int64 |
| analysis/api/g5_c2.npz | input_digest | (64,) | <U64 |
| analysis/api/g5_c2.npz | sharing | (64,) | int64 |
| analysis/api/g5_c2.npz | sharing128 | (64,) | int64 |
| analysis/api/g5_c2.npz | key_digest | (64,) | <U64 |
| analysis/api/g6_c2.npz | met | (64, 4096, 7) | float64 |
| analysis/api/g6_c2.npz | gibbs | (64, 128, 7) | float64 |
| analysis/api/g6_c2.npz | errors | (64, 2) | float64 |
| analysis/api/g6_c2.npz | paired_native | (64,) | int64 |
| analysis/api/g6_c2.npz | input_digest | (64,) | <U64 |
| analysis/api/g6_c2.npz | sharing | (64,) | int64 |
| analysis/api/g6_c2.npz | sharing128 | (64,) | int64 |
| analysis/api/g6_c2.npz | key_digest | (64,) | <U64 |
| analysis/api/g7_c2.npz | met | (64, 4096, 7) | float64 |
| analysis/api/g7_c2.npz | gibbs | (64, 128, 7) | float64 |
| analysis/api/g7_c2.npz | errors | (64, 2) | float64 |
| analysis/api/g7_c2.npz | paired_native | (64,) | int64 |
| analysis/api/g7_c2.npz | input_digest | (64,) | <U64 |
| analysis/api/g7_c2.npz | sharing | (64,) | int64 |
| analysis/api/g7_c2.npz | sharing128 | (64,) | int64 |
| analysis/api/g7_c2.npz | key_digest | (64,) | <U64 |
| analysis/api/paths.npz | c0_h0_L128 | (512, 21) | float64 |
| analysis/api/paths.npz | c0_h0_L512 | (512, 21) | float64 |
| analysis/api/paths.npz | c0_h0_L4096 | (512, 21) | float64 |
| analysis/api/paths.npz | c0_h1_L128 | (512, 21) | float64 |
| analysis/api/paths.npz | c1_h0_L128 | (512, 21) | float64 |
| analysis/api/paths.npz | c1_h0_L512 | (512, 21) | float64 |
| analysis/api/paths.npz | c1_h1_L128 | (512, 21) | float64 |
| analysis/api/paths.npz | c2_h0_L128 | (512, 21) | float64 |
| analysis/api/paths.npz | c2_h0_L512 | (512, 21) | float64 |
| analysis/api/paths.npz | c2_h0_L4096 | (512, 21) | float64 |
| analysis/api/paths.npz | c2_h1_L128 | (512, 21) | float64 |
| analysis/api/paths.npz | c3_h0_L128 | (512, 21) | float64 |
| analysis/api/paths.npz | c3_h0_L512 | (512, 21) | float64 |
| analysis/api/paths.npz | c3_h1_L128 | (512, 21) | float64 |
| analysis/archive/regenerated.npz | 30122400_0_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122400_1_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122400_2_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122400_3_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122400_4_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122400_5_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_0_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_0_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_0_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_0_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_0_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_0_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_0_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_1_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_1_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_1_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_1_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_1_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_1_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_1_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_2_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_2_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_2_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_2_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_2_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_2_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_2_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_3_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_3_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_3_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_3_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_3_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_3_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_3_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_4_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_4_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_4_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_4_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_4_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_4_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_4_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_5_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_5_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_5_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_5_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_5_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_5_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122401_5_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122500_0_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122500_1_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122500_2_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122500_3_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122500_4_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122500_6_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122500_7_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122500_8_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122500_9_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_0_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_0_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_0_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_0_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_0_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_0_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_0_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_1_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_1_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_1_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_1_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_1_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_1_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_1_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_2_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_2_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_2_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_2_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_2_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_2_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_2_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_3_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_3_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_3_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_3_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_3_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_3_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_3_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_4_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_4_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_4_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_4_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_4_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_4_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_4_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_6_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_6_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_6_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_6_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_6_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_6_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_6_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_7_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_7_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_7_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_7_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_7_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_7_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_7_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_8_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_8_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_8_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_8_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_8_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_8_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_8_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_9_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_9_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_9_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_9_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_9_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_9_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122501_9_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_0_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_0_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_0_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_0_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_0_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_0_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_0_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_1_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_1_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_1_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_1_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_1_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_1_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_1_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_2_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_2_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_2_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_2_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_2_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_2_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_2_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_3_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_3_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_3_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_3_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_3_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_3_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_3_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_4_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_4_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_4_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_4_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_4_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_4_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122502_4_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122520_0_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122520_1_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122520_2_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122520_3_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122520_4_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122520_5_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122520_6_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122520_7_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122520_8_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122520_9_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_0_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_0_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_0_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_0_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_0_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_0_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_0_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_1_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_1_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_1_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_1_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_1_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_1_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_1_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_2_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_2_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_2_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_2_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_2_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_2_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_2_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_3_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_3_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_3_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_3_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_3_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_3_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_3_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_4_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_4_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_4_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_4_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_4_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_4_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_4_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_5_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_5_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_5_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_5_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_5_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_5_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_5_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_6_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_6_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_6_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_6_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_6_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_6_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_6_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_7_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_7_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_7_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_7_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_7_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_7_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_7_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_8_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_8_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_8_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_8_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_8_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_8_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_8_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_9_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_9_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_9_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_9_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_9_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_9_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122521_9_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_1_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_2_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_3_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_1_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_2_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_5_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_10_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_4_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_2_5_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_1_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_2_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_3_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_1_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_2_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_5_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_10_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_4_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_4_5_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_1_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_2_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_3_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_1_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_2_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_5_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_10_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_4_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_5_5_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_1_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_2_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_3_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_1_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_2_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_5_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_10_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_4_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_6_5_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_1_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_2_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_3_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_1_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_2_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_5_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_10_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_4_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_10 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_11 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_12 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_13 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_14 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_15 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_16 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_17 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_18 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122600_8_5_20_19 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122610_2_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122610_4_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122610_6_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122610_8_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122612_2_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122612_4_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122612_6_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122612_8_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_2_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_2_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_2_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_2_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_2_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_2_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_2_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_2_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_2_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_4_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_4_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_4_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_4_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_4_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_4_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_4_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_4_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_4_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_6_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_6_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_6_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_6_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_6_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_6_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_6_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_6_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_6_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_8_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_8_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_8_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_8_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_8_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_8_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_8_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_8_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122621_8_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_2_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_2_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_2_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_2_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_2_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_2_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_2_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_2_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_2_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_4_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_4_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_4_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_4_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_4_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_4_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_4_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_4_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_4_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_6_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_6_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_6_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_6_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_6_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_6_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_6_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_6_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_6_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_8_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_8_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_8_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_8_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_8_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_8_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_8_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_8_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122622_8_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_2_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_2_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_2_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_2_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_2_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_2_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_4_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_4_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_4_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_4_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_4_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_4_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_6_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_6_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_6_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_6_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_6_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_6_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_8_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_8_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_8_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_8_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_8_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122623_8_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_0_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_0_1_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_0_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_0_2_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_0_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_0_3_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_0_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_0_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_0_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_0_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_0_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_0_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_0_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_0_5_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_1_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_1_1_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_1_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_1_2_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_1_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_1_3_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_1_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_1_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_1_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_1_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_1_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_1_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_1_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_1_5_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_2_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_2_1_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_2_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_2_2_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_2_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_2_3_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_2_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_2_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_2_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_2_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_2_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_2_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_2_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_2_5_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_3_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_3_1_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_3_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_3_2_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_3_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_3_3_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_3_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_3_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_3_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_3_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_3_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_3_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_3_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_3_5_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_4_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_4_1_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_4_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_4_2_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_4_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_4_3_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_4_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_4_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_4_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_4_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_4_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_4_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_4_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122624_4_5_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_2_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_2_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_2_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_2_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_2_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_2_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_2_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_2_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_2_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_4_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_4_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_4_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_4_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_4_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_4_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_4_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_4_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_4_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_6_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_6_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_6_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_6_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_6_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_6_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_6_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_6_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_6_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_8_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_8_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_8_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_8_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_8_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_8_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_8_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_8_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122625_8_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122630_2_0_0_0 | (64, 3) | int32 |
| analysis/archive/regenerated.npz | 30122630_4_0_0_0 | (64, 3) | int32 |
| analysis/archive/regenerated.npz | 30122630_6_0_0_0 | (64, 3) | int32 |
| analysis/archive/regenerated.npz | 30122630_8_0_0_0 | (64, 3) | int32 |
| analysis/archive/regenerated.npz | 30122631_2_0_0_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122631_4_0_0_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122631_6_0_0_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122631_8_0_0_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122632_2_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122632_4_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122632_6_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122632_8_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_2_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_2_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_2_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_2_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_2_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_2_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_2_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_2_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_2_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_4_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_4_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_4_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_4_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_4_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_4_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_4_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_4_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_4_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_6_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_6_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_6_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_6_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_6_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_6_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_6_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_6_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_6_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_8_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_8_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_8_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_8_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_8_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_8_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_8_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_8_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122701_8_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_1_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_1_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_2_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_2_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_3_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_3_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_5_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_10_5_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_1_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_1_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_2_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_2_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_3_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_3_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_5_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_11_5_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_1_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_1_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_2_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_2_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_3_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_3_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_5_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_12_5_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_1_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_1_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_2_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_2_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_3_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_3_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_5_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122711_13_5_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_1_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_1_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_1_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_1_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_1_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_1_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_1_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_1_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_1_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_2_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_2_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_2_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_2_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_2_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_2_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_2_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_2_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_2_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_3_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_3_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_3_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_3_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_3_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_3_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_3_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_3_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_3_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_2_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_2_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_2_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_2_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_2_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_2_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_2_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_5_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_5_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_5_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_5_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_5_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_5_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_5_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_4_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_5_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_5_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_5_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_5_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_5_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_5_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_5_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_5_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_10_5_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_1_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_1_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_1_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_1_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_1_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_1_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_1_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_1_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_1_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_2_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_2_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_2_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_2_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_2_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_2_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_2_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_2_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_2_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_3_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_3_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_3_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_3_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_3_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_3_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_3_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_3_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_3_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_2_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_2_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_2_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_2_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_2_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_2_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_2_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_5_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_5_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_5_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_5_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_5_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_5_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_5_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_4_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_5_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_5_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_5_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_5_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_5_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_5_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_5_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_5_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_11_5_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_1_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_1_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_1_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_1_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_1_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_1_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_1_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_1_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_1_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_2_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_2_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_2_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_2_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_2_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_2_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_2_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_2_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_2_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_3_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_3_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_3_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_3_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_3_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_3_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_3_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_3_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_3_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_2_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_2_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_2_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_2_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_2_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_2_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_2_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_5_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_5_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_5_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_5_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_5_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_5_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_5_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_4_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_5_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_5_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_5_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_5_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_5_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_5_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_5_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_5_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_12_5_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_1_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_1_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_1_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_1_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_1_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_1_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_1_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_1_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_1_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_1_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_2_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_2_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_2_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_2_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_2_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_2_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_2_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_2_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_2_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_2_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_3_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_3_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_3_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_3_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_3_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_3_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_3_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_3_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_3_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_3_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_2_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_2_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_2_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_2_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_2_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_2_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_2_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_2_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_2_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_2_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_5_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_5_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_5_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_5_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_5_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_5_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_5_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_5_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_5_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_5_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_4_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_5_20_0 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_5_20_1 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_5_20_2 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_5_20_3 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_5_20_4 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_5_20_5 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_5_20_6 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_5_20_7 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_5_20_8 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 30122801_13_5_20_9 | (128, 3) | int32 |
| analysis/archive/regenerated.npz | 0_2_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 0_6_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 0_8_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 0_4_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 0_10_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 0_11_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 0_12_0_0_0 | (384, 3) | int32 |
| analysis/archive/regenerated.npz | 0_13_0_0_0 | (384, 3) | int32 |
| analysis/components/case_0_2.npz | state | (96, 4096, 6) | float64 |
| analysis/components/case_0_2.npz | decisions | (96, 27, 2) | int16 |
| analysis/components/case_0_2.npz | mc | (96,) | int64 |
| analysis/components/case_0_2.npz | err | (96,) | float64 |
| analysis/components/case_0_2.npz | shared | (96,) | int64 |
| analysis/components/case_0_2.npz | first | (96,) | <U64 |
| analysis/components/case_0_2.npz | margin | (96,) | float64 |
| analysis/components/case_1_2.npz | state | (96, 4096, 6) | float64 |
| analysis/components/case_1_2.npz | decisions | (96, 27, 2) | int16 |
| analysis/components/case_1_2.npz | mc | (96,) | int64 |
| analysis/components/case_1_2.npz | err | (96,) | float64 |
| analysis/components/case_1_2.npz | shared | (96,) | int64 |
| analysis/components/case_1_2.npz | first | (96,) | <U64 |
| analysis/components/case_1_2.npz | margin | (96,) | float64 |
| analysis/components/case_2_2.npz | state | (96, 4096, 6) | float64 |
| analysis/components/case_2_2.npz | decisions | (96, 27, 2) | int16 |
| analysis/components/case_2_2.npz | mc | (96,) | int64 |
| analysis/components/case_2_2.npz | err | (96,) | float64 |
| analysis/components/case_2_2.npz | shared | (96,) | int64 |
| analysis/components/case_2_2.npz | first | (96,) | <U64 |
| analysis/components/case_2_2.npz | margin | (96,) | float64 |
| analysis/components/case_3_2.npz | state | (96, 4096, 6) | float64 |
| analysis/components/case_3_2.npz | decisions | (96, 27, 2) | int16 |
| analysis/components/case_3_2.npz | mc | (96,) | int64 |
| analysis/components/case_3_2.npz | err | (96,) | float64 |
| analysis/components/case_3_2.npz | shared | (96,) | int64 |
| analysis/components/case_3_2.npz | first | (96,) | <U64 |
| analysis/components/case_3_2.npz | margin | (96,) | float64 |
| analysis/components/case_4_2.npz | state | (96, 4096, 6) | float64 |
| analysis/components/case_4_2.npz | decisions | (96, 27, 2) | int16 |
| analysis/components/case_4_2.npz | mc | (96,) | int64 |
| analysis/components/case_4_2.npz | err | (96,) | float64 |
| analysis/components/case_4_2.npz | shared | (96,) | int64 |
| analysis/components/case_4_2.npz | first | (96,) | <U64 |
| analysis/components/case_4_2.npz | margin | (96,) | float64 |
| analysis/components/case_5_2.npz | state | (96, 4096, 6) | float64 |
| analysis/components/case_5_2.npz | decisions | (96, 27, 2) | int16 |
| analysis/components/case_5_2.npz | mc | (96,) | int64 |
| analysis/components/case_5_2.npz | err | (96,) | float64 |
| analysis/components/case_5_2.npz | shared | (96,) | int64 |
| analysis/components/case_5_2.npz | first | (96,) | <U64 |
| analysis/components/case_5_2.npz | margin | (96,) | float64 |
| analysis/components/case_6_2.npz | state | (96, 4096, 6) | float64 |
| analysis/components/case_6_2.npz | decisions | (96, 27, 2) | int16 |
| analysis/components/case_6_2.npz | mc | (96,) | int64 |
| analysis/components/case_6_2.npz | err | (96,) | float64 |
| analysis/components/case_6_2.npz | shared | (96,) | int64 |
| analysis/components/case_6_2.npz | first | (96,) | <U64 |
| analysis/components/case_6_2.npz | margin | (96,) | float64 |
| analysis/components/case_7_2.npz | state | (96, 4096, 6) | float64 |
| analysis/components/case_7_2.npz | decisions | (96, 27, 2) | int16 |
| analysis/components/case_7_2.npz | mc | (96,) | int64 |
| analysis/components/case_7_2.npz | err | (96,) | float64 |
| analysis/components/case_7_2.npz | shared | (96,) | int64 |
| analysis/components/case_7_2.npz | first | (96,) | <U64 |
| analysis/components/case_7_2.npz | margin | (96,) | float64 |
| analysis/cursors/condition_2.npz | state | (8, 96, 5, 128, 7) | float64 |
| analysis/cursors/condition_2.npz | index | (8, 96, 5, 2) | int64 |
| analysis/cursors/condition_2.npz | dec | (8, 96, 5, 2, 2) | int16 |
| analysis/cursors/condition_2.npz | shared | (8, 96) | int64 |
| analysis/openjij/cell_0_2.npz | mask_total | (64,) | int64 |
| analysis/openjij/cell_0_2.npz | mask_prefix | (64,) | int64 |
| analysis/openjij/cell_0_2.npz | inputs | (64,) | <U64 |
| analysis/openjij/cell_0_2.npz | keysha | (64,) | <U64 |
| analysis/openjij/cell_0_2.npz | 0state | (64, 4096, 7) | float64 |
| analysis/openjij/cell_0_2.npz | 0decisions | (64, 3, 9, 2) | int16 |
| analysis/openjij/cell_0_2.npz | 0mc | (64, 3) | int16 |
| analysis/openjij/cell_0_2.npz | 0margin | (64,) | float64 |
| analysis/openjij/cell_0_2.npz | 1state | (64, 512, 7) | float64 |
| analysis/openjij/cell_0_2.npz | 1decisions | (64, 2, 9, 2) | int16 |
| analysis/openjij/cell_0_2.npz | 1mc | (64, 2) | int16 |
| analysis/openjij/cell_0_2.npz | 1margin | (64,) | float64 |
| analysis/openjij/cell_1_2.npz | mask_total | (64,) | int64 |
| analysis/openjij/cell_1_2.npz | mask_prefix | (64,) | int64 |
| analysis/openjij/cell_1_2.npz | inputs | (64,) | <U64 |
| analysis/openjij/cell_1_2.npz | keysha | (64,) | <U64 |
| analysis/openjij/cell_1_2.npz | 0state | (64, 4096, 7) | float64 |
| analysis/openjij/cell_1_2.npz | 0decisions | (64, 3, 9, 2) | int16 |
| analysis/openjij/cell_1_2.npz | 0mc | (64, 3) | int16 |
| analysis/openjij/cell_1_2.npz | 0margin | (64,) | float64 |
| analysis/openjij/cell_1_2.npz | 1state | (64, 512, 7) | float64 |
| analysis/openjij/cell_1_2.npz | 1decisions | (64, 2, 9, 2) | int16 |
| analysis/openjij/cell_1_2.npz | 1mc | (64, 2) | int16 |
| analysis/openjij/cell_1_2.npz | 1margin | (64,) | float64 |
| analysis/openjij/cell_2_2.npz | mask_total | (64,) | int64 |
| analysis/openjij/cell_2_2.npz | mask_prefix | (64,) | int64 |
| analysis/openjij/cell_2_2.npz | inputs | (64,) | <U64 |
| analysis/openjij/cell_2_2.npz | keysha | (64,) | <U64 |
| analysis/openjij/cell_2_2.npz | 0state | (64, 4096, 7) | float64 |
| analysis/openjij/cell_2_2.npz | 0decisions | (64, 3, 9, 2) | int16 |
| analysis/openjij/cell_2_2.npz | 0mc | (64, 3) | int16 |
| analysis/openjij/cell_2_2.npz | 0margin | (64,) | float64 |
| analysis/openjij/cell_2_2.npz | 1state | (64, 512, 7) | float64 |
| analysis/openjij/cell_2_2.npz | 1decisions | (64, 2, 9, 2) | int16 |
| analysis/openjij/cell_2_2.npz | 1mc | (64, 2) | int16 |
| analysis/openjij/cell_2_2.npz | 1margin | (64,) | float64 |
| analysis/openjij/cell_3_2.npz | mask_total | (64,) | int64 |
| analysis/openjij/cell_3_2.npz | mask_prefix | (64,) | int64 |
| analysis/openjij/cell_3_2.npz | inputs | (64,) | <U64 |
| analysis/openjij/cell_3_2.npz | keysha | (64,) | <U64 |
| analysis/openjij/cell_3_2.npz | 0state | (64, 4096, 7) | float64 |
| analysis/openjij/cell_3_2.npz | 0decisions | (64, 3, 9, 2) | int16 |
| analysis/openjij/cell_3_2.npz | 0mc | (64, 3) | int16 |
| analysis/openjij/cell_3_2.npz | 0margin | (64,) | float64 |
| analysis/openjij/cell_3_2.npz | 1state | (64, 512, 7) | float64 |
| analysis/openjij/cell_3_2.npz | 1decisions | (64, 2, 9, 2) | int16 |
| analysis/openjij/cell_3_2.npz | 1mc | (64, 2) | int16 |
| analysis/openjij/cell_3_2.npz | 1margin | (64,) | float64 |
| analysis/openjij/cell_4_2.npz | mask_total | (64,) | int64 |
| analysis/openjij/cell_4_2.npz | mask_prefix | (64,) | int64 |
| analysis/openjij/cell_4_2.npz | inputs | (64,) | <U64 |
| analysis/openjij/cell_4_2.npz | keysha | (64,) | <U64 |
| analysis/openjij/cell_4_2.npz | 0state | (64, 4096, 7) | float64 |
| analysis/openjij/cell_4_2.npz | 0decisions | (64, 3, 9, 2) | int16 |
| analysis/openjij/cell_4_2.npz | 0mc | (64, 3) | int16 |
| analysis/openjij/cell_4_2.npz | 0margin | (64,) | float64 |
| analysis/openjij/cell_4_2.npz | 1state | (64, 512, 7) | float64 |
| analysis/openjij/cell_4_2.npz | 1decisions | (64, 2, 9, 2) | int16 |
| analysis/openjij/cell_4_2.npz | 1mc | (64, 2) | int16 |
| analysis/openjij/cell_4_2.npz | 1margin | (64,) | float64 |
| analysis/openjij/cell_5_2.npz | mask_total | (64,) | int64 |
| analysis/openjij/cell_5_2.npz | mask_prefix | (64,) | int64 |
| analysis/openjij/cell_5_2.npz | inputs | (64,) | <U64 |
| analysis/openjij/cell_5_2.npz | keysha | (64,) | <U64 |
| analysis/openjij/cell_5_2.npz | 0state | (64, 4096, 7) | float64 |
| analysis/openjij/cell_5_2.npz | 0decisions | (64, 3, 9, 2) | int16 |
| analysis/openjij/cell_5_2.npz | 0mc | (64, 3) | int16 |
| analysis/openjij/cell_5_2.npz | 0margin | (64,) | float64 |
| analysis/openjij/cell_5_2.npz | 1state | (64, 512, 7) | float64 |
| analysis/openjij/cell_5_2.npz | 1decisions | (64, 2, 9, 2) | int16 |
| analysis/openjij/cell_5_2.npz | 1mc | (64, 2) | int16 |
| analysis/openjij/cell_5_2.npz | 1margin | (64,) | float64 |
| analysis/openjij/cell_6_2.npz | mask_total | (64,) | int64 |
| analysis/openjij/cell_6_2.npz | mask_prefix | (64,) | int64 |
| analysis/openjij/cell_6_2.npz | inputs | (64,) | <U64 |
| analysis/openjij/cell_6_2.npz | keysha | (64,) | <U64 |
| analysis/openjij/cell_6_2.npz | 0state | (64, 4096, 7) | float64 |
| analysis/openjij/cell_6_2.npz | 0decisions | (64, 3, 9, 2) | int16 |
| analysis/openjij/cell_6_2.npz | 0mc | (64, 3) | int16 |
| analysis/openjij/cell_6_2.npz | 0margin | (64,) | float64 |
| analysis/openjij/cell_6_2.npz | 1state | (64, 512, 7) | float64 |
| analysis/openjij/cell_6_2.npz | 1decisions | (64, 2, 9, 2) | int16 |
| analysis/openjij/cell_6_2.npz | 1mc | (64, 2) | int16 |
| analysis/openjij/cell_6_2.npz | 1margin | (64,) | float64 |
| analysis/openjij/cell_7_2.npz | mask_total | (64,) | int64 |
| analysis/openjij/cell_7_2.npz | mask_prefix | (64,) | int64 |
| analysis/openjij/cell_7_2.npz | inputs | (64,) | <U64 |
| analysis/openjij/cell_7_2.npz | keysha | (64,) | <U64 |
| analysis/openjij/cell_7_2.npz | 0state | (64, 4096, 7) | float64 |
| analysis/openjij/cell_7_2.npz | 0decisions | (64, 3, 9, 2) | int16 |
| analysis/openjij/cell_7_2.npz | 0mc | (64, 3) | int16 |
| analysis/openjij/cell_7_2.npz | 0margin | (64,) | float64 |
| analysis/openjij/cell_7_2.npz | 1state | (64, 512, 7) | float64 |
| analysis/openjij/cell_7_2.npz | 1decisions | (64, 2, 9, 2) | int16 |
| analysis/openjij/cell_7_2.npz | 1mc | (64, 2) | int16 |
| analysis/openjij/cell_7_2.npz | 1margin | (64,) | float64 |
| analysis/training_rates/decisions.npz | fitted | (30, 8, 2, 3, 3, 64, 2) | int16 |
| analysis/training_rates/decisions.npz | diagnosis | (30, 8, 2, 3, 3, 64, 3) | float64 |
| analysis/training_rates/decisions.npz | controls | (30, 11, 3, 64, 2) | int16 |
| analysis/training_rates/decisions.npz | terminal_num | (30, 3, 64) | <U40 |
| analysis/training_rates/decisions.npz | terminal_exp | (30, 3, 64) | int16 |
| analysis/transfer/holdout/decisions.npz | trained2 | (8, 8, 5, 5, 128, 2) | int16 |
| analysis/transfer/holdout/decisions.npz | fixed2 | (8, 12, 5, 128, 2) | int16 |
| analysis/transfer/holdout/decisions.npz | label2 | (12,) | <U15 |
| analysis/transfer/holdout/decisions.npz | labels | (5,) | <U9 |
| analysis/variance/system0.npz | energy | (4, 256, 4, 128, 4) | float64 |
| analysis/variance/system0.npz | spin | (4, 256, 4, 128, 4) | int16 |
| analysis/variance/system0.npz | stats | (4, 256, 4, 128, 2) | int32 |
| analysis/variance/system0.npz | copy | (4, 256, 128, 2) | bool |
| analysis/variance/system1.npz | energy | (4, 256, 4, 128, 4) | float64 |
| analysis/variance/system1.npz | spin | (4, 256, 4, 128, 4) | int16 |
| analysis/variance/system1.npz | stats | (4, 256, 4, 128, 2) | int32 |
| analysis/variance/system1.npz | copy | (4, 256, 128, 2) | bool |
| analysis/variance/system2.npz | energy | (4, 256, 4, 128, 4) | float64 |
| analysis/variance/system2.npz | spin | (4, 256, 4, 128, 4) | int16 |
| analysis/variance/system2.npz | stats | (4, 256, 4, 128, 2) | int32 |
| analysis/variance/system2.npz | copy | (4, 256, 128, 2) | bool |
| analysis/variance/system3.npz | energy | (4, 256, 4, 128, 4) | float64 |
| analysis/variance/system3.npz | spin | (4, 256, 4, 128, 4) | int16 |
| analysis/variance/system3.npz | stats | (4, 256, 4, 128, 2) | int32 |
| analysis/variance/system3.npz | copy | (4, 256, 128, 2) | bool |


## Draw allocation supplement

See the [extension guide](extension/README.md) for condition codes, pairing and denominators.

| File | Key | Shape | Type |
| --- | --- | --- | --- |
| extension/schedule_summary.npz | cvd | (4, 8, 96, 5, 3) | float64 |
| extension/schedule_summary.npz | reads | (4, 8, 96, 5, 2) | int64 |
| extension/schedule_summary.npz | signed | (4, 8, 96, 5, 128, 2) | int16 |
| extension/schedule_summary.npz | dec | (4, 8, 96, 5, 2, 2) | int16 |

## Replay coverage in 2.4.0

| File | Key | Shape | Type |
| --- | --- | --- | --- |
| analysis/observations.npz | training | (8, 384, 3) | int32 |
| analysis/observations.npz | evaluation | (8, 8, 64, 128, 3) | int32 |
| extension/refits.npz | Potts | (8, 8, 5, 64, 2) | int16 |
| extension/refits.npz | Matched | (8, 8, 5, 64, 2) | int16 |
| extension/refits.npz | Additional | (8, 8, 5, 128, 2) | int16 |
| extension/kernels.npz | signed | (4, 5, 128, 6, 128, 8) | int32 |
| extension/kernels.npz | mask | (4, 5, 128, 128, 2) | bool |
| extension/kernels.npz | reads | (4, 5, 128, 128, 2, 2) | int32 |
| extension/kernels.npz | cost_hit | (4, 5, 128, 6, 10, 2) | int16 |
| extension/kernels.npz | subset0 | (451,) | int64 |
| extension/kernels.npz | perm0 | (4, 484) | int64 |
| extension/kernels.npz | overlap0 | (4,) | int64 |
| extension/kernels.npz | size0 | (2,) | int64 |
| extension/kernels.npz | subset1 | (1113,) | int64 |
| extension/kernels.npz | perm1 | (4, 678) | int64 |
| extension/kernels.npz | overlap1 | (4,) | int64 |
| extension/kernels.npz | size1 | (2,) | int64 |
| extension/kernels.npz | subset2 | (400,) | int64 |
| extension/kernels.npz | perm2 | (4, 800) | int64 |
| extension/kernels.npz | overlap2 | (4,) | int64 |
| extension/kernels.npz | size2 | (2,) | int64 |
| extension/kernels.npz | subset3 | (158,) | int64 |
| extension/kernels.npz | perm3 | (4, 416) | int64 |
| extension/kernels.npz | overlap3 | (4,) | int64 |
| extension/kernels.npz | size3 | (2,) | int64 |
| extension/energy0.npz | signed | (8, 64, 4096, 2) | int16 |
| extension/energy0.npz | distance | (8, 64, 4096) | int64 |
| extension/energy0.npz | cost_hit | (8, 64, 3, 11, 2) | int16 |
| extension/energy1.npz | signed | (8, 64, 512, 2) | int16 |
| extension/energy1.npz | distance | (8, 64, 512) | int64 |
| extension/energy1.npz | cost_hit | (8, 64, 2, 11, 2) | int16 |
| extension/energy2.npz | signed | (8, 64, 4096, 2) | int16 |
| extension/energy2.npz | distance | (8, 64, 4096) | int64 |
| extension/energy2.npz | cost_hit | (8, 64, 3, 11, 2) | int16 |
| extension/energy3.npz | signed | (8, 64, 512, 2) | int16 |
| extension/energy3.npz | distance | (8, 64, 512) | int64 |
| extension/energy3.npz | cost_hit | (8, 64, 2, 11, 2) | int16 |
