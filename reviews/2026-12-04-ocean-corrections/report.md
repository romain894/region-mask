# Controlled ocean correction review

Reference: `ad0760a3b3210aba51593a92bc5935f2b987feca`.

Production data and baseline are unchanged. This is a review experiment, not approval of any boundary.

## Measurement

WGS84 surface-Jacobian integration over straight EPSG:4326 edges; signed fan triangles with 8/16-order quadrature error estimate plus roundoff. No seam wrapping, geometry repair, sliver deletion or geodesic reinterpretation. Uncertainty is numerical only, not a certified bound or source accuracy.

Net is added minus removed; changed is added plus removed. A transfer appears in both affected regions. Uncertainty does not include input-coordinate or geographical uncertainty. Exact geometry acceptance remains unchanged.

## Total versus pinned baseline

| Region | Added km² | Removed km² | Net km² | Changed km² | Numerical uncertainty km² |
|---|---:|---:|---:|---:|---:|
| Arctic Ocean | 199.641558 | 2284.06356 | -2084.422 | 2483.70511 | 3.95592781e-10 |
| Baltic Sea | 3.12062852e-12 | 0.00331032211 | -0.0033103221 | 0.00331032211 | 1.69188503e-15 |
| Caspian Sea | 1.34089695e-13 | 0.000115383557 | -0.000115383557 | 0.000115383557 | 5.60234157e-17 |
| Indian Ocean | 134.840895 | 43.8770305 | 90.9638647 | 178.717926 | 4.06992017e-12 |
| Mediterranean Region | 1057.49125 | 10.3956822 | 1047.09557 | 1067.88693 | 1.84145314e-11 |
| North Atlantic Ocean | 153.377347 | 1257.15913 | -1103.78178 | 1410.53647 | 2.90063711e-11 |
| North Pacific Ocean | 2215.30655 | 88.547326 | 2126.75923 | 2303.85388 | 2.93964082e-10 |
| South China and Easter Archipelagic Seas | 113.681096 | 46.820449 | 66.8606472 | 160.501545 | 3.75016935e-12 |
| South Pacific Ocean | 63.2358387 | 162.575949 | -99.3401098 | 225.811787 | 6.87390887e-12 |
| Southern Atlantic Ocean | 0.800363572 | 2.45991331 | -1.65954973 | 3.26027688 | 4.93711584e-14 |
| Southern Ocean | 1.88447012e-11 | 43.0597054 | -43.0597054 | 43.0597054 | 6.72178242e-13 |

## Controlled sequence

Each table compares to the preceding stage, not directly to baseline. Effects depend on order and interact. Legacy rerun uses the current production marine-name mapping (so mapping fixes such as Smith Sound appear here versus the pinned baseline). Explicit repair measures repair-policy differences beyond repairs already implicit in the historical overlay. Country clipping may also change nearest-first assignments through gap connectivity. Gap inference includes deterministic grouping and replacement of the old nearest-first policy with symmetric non-shared-boundary Voronoi splitting. Stage 06 isolates Gibraltar; stage 07 adds the remaining explicit local boundary conventions (Shetland, Sunda Strait, SW Sumbawa, Talaud Islands, West Papua, Tasmania South East Cape).

### 01_legacy_rerun

| Region | Added km² | Removed km² | Net km² | Changed km² | Numerical uncertainty km² |
|---|---:|---:|---:|---:|---:|
| Arctic Ocean | 0 | 2142.61343 | -2142.61343 | 2142.61343 | 3.82296194e-10 |
| Baltic Sea | 0 | 0 | 0 | 0 | 0 |
| Caspian Sea | 0 | 0 | 0 | 0 | 0 |
| Indian Ocean | 0 | 0 | 0 | 0 | 0 |
| Mediterranean Region | 0 | 0 | 0 | 0 | 0 |
| North Atlantic Ocean | 0 | 0 | 0 | 0 | 0 |
| North Pacific Ocean | 2142.61343 | 0 | 2142.61343 | 2142.61343 | 2.8606338e-10 |
| South China and Easter Archipelagic Seas | 0 | 0 | 0 | 0 | 0 |
| South Pacific Ocean | 0 | 0 | 0 | 0 | 0 |
| Southern Atlantic Ocean | 0 | 0 | 0 | 0 | 0 |
| Southern Ocean | 0 | 0 | 0 | 0 | 0 |

### 02_explicit_water_repair

| Region | Added km² | Removed km² | Net km² | Changed km² | Numerical uncertainty km² |
|---|---:|---:|---:|---:|---:|
| Arctic Ocean | 0 | 0 | 0 | 0 | 0 |
| Baltic Sea | 0 | 0 | 0 | 0 | 0 |
| Caspian Sea | 0 | 0 | 0 | 0 | 0 |
| Indian Ocean | 0 | 0 | 0 | 0 | 0 |
| Mediterranean Region | 0 | 0 | 0 | 0 | 0 |
| North Atlantic Ocean | 0 | 0 | 0 | 0 | 0 |
| North Pacific Ocean | 0 | 0 | 0 | 0 | 0 |
| South China and Easter Archipelagic Seas | 0 | 0 | 0 | 0 | 0 |
| South Pacific Ocean | 0 | 0 | 0 | 0 | 0 |
| Southern Atlantic Ocean | 0 | 0 | 0 | 0 | 0 |
| Southern Ocean | 0 | 0 | 0 | 0 | 0 |

### 03_country_clipping

| Region | Added km² | Removed km² | Net km² | Changed km² | Numerical uncertainty km² |
|---|---:|---:|---:|---:|---:|
| Arctic Ocean | 0 | 0.0109130494 | -0.0109130494 | 0.0109130494 | 9.89004842e-16 |
| Baltic Sea | 2.45216212e-14 | 0.0033103221 | -0.0033103221 | 0.0033103221 | 1.13276343e-16 |
| Caspian Sea | 0 | 0.000115383557 | -0.000115383557 | 0.000115383557 | 4.67877056e-17 |
| Indian Ocean | 9.326908e-13 | 0.391989695 | -0.391989695 | 0.391989695 | 4.27053174e-14 |
| Mediterranean Region | 8.42218631e-16 | 0.0277953199 | -0.0277953199 | 0.0277953199 | 4.24836698e-15 |
| North Atlantic Ocean | 2.67016113e-16 | 0.0263170661 | -0.0263170661 | 0.0263170661 | 5.84365438e-15 |
| North Pacific Ocean | 4.49032245e-13 | 0.063852439 | -0.063852439 | 0.063852439 | 7.36539953e-15 |
| South China and Easter Archipelagic Seas | 0 | 0.0116796023 | -0.0116796023 | 0.0116796023 | 4.20048399e-16 |
| South Pacific Ocean | 0 | 0.0111764928 | -0.0111764928 | 0.0111764928 | 2.49528674e-16 |
| Southern Atlantic Ocean | 2.53770951e-12 | 0.00271660799 | -0.00271660798 | 0.00271660799 | 9.41628762e-16 |
| Southern Ocean | 0 | 0.0373950034 | -0.0373950034 | 0.0373950034 | 4.32579024e-15 |

### 04_coarse_seam

| Region | Added km² | Removed km² | Net km² | Changed km² | Numerical uncertainty km² |
|---|---:|---:|---:|---:|---:|
| Arctic Ocean | 2.16013125e-12 | 0 | 2.16013125e-12 | 2.16013125e-12 | 6.23053211e-19 |
| Baltic Sea | 0 | 0 | 0 | 0 | 0 |
| Caspian Sea | 0 | 0 | 0 | 0 | 0 |
| Indian Ocean | 0 | 0 | 0 | 0 | 0 |
| Mediterranean Region | 0 | 0 | 0 | 0 | 0 |
| North Atlantic Ocean | 0 | 0 | 0 | 0 | 0 |
| North Pacific Ocean | 3.05156071e-14 | 20.1269446 | -20.1269446 | 20.1269446 | 2.89861584e-13 |
| South China and Easter Archipelagic Seas | 0 | 0 | 0 | 0 | 0 |
| South Pacific Ocean | 62.3488914 | 8.10640834e-13 | 62.3488914 | 62.3488914 | 3.90707545e-12 |
| Southern Atlantic Ocean | 0 | 0 | 0 | 0 | 0 |
| Southern Ocean | 3.88402515e-13 | 42.2219468 | -42.2219468 | 42.2219468 | 6.4902753e-13 |

### 05_gap_inference

| Region | Added km² | Removed km² | Net km² | Changed km² | Numerical uncertainty km² |
|---|---:|---:|---:|---:|---:|
| Arctic Ocean | 202.761468 | 8.51348614e-11 | 202.761468 | 202.761468 | 7.02850488e-12 |
| Baltic Sea | 0 | 1.52965135e-12 | -1.52965135e-12 | 1.52965135e-12 | 1.2571207e-16 |
| Caspian Sea | 1.34089695e-13 | 3.64766107e-13 | -2.30676413e-13 | 4.98855802e-13 | 9.23571019e-18 |
| Indian Ocean | 6.04724582 | 23.8657613 | -17.8185155 | 29.9130071 | 4.55589408e-13 |
| Mediterranean Region | 8.13048502e-12 | 25.9728725 | -25.9728725 | 25.9728725 | 4.4426316e-13 |
| North Atlantic Ocean | 27.5431219 | 202.761468 | -175.218346 | 230.30459 | 7.986361e-12 |
| North Pacific Ocean | 74.510502 | 6.14642539e-11 | 74.510502 | 74.510502 | 1.58746153e-12 |
| South China and Easter Archipelagic Seas | 25.7052877 | 41.4814323 | -15.7761446 | 67.1867199 | 1.05191909e-12 |
| South Pacific Ocean | 0.886947254 | 40.9158419 | -40.0288947 | 41.8027892 | 6.10514842e-13 |
| Southern Atlantic Ocean | 0.800363572 | 2.4571967 | -1.65683313 | 3.25756027 | 4.79863077e-14 |
| Southern Ocean | 1.84562987e-11 | 0.800363573 | -0.800363573 | 0.800363573 | 1.89498222e-14 |

### 06_gibraltar

| Region | Added km² | Removed km² | Net km² | Changed km² | Numerical uncertainty km² |
|---|---:|---:|---:|---:|---:|
| Arctic Ocean | 0 | 0 | 0 | 0 | 0 |
| Baltic Sea | 0 | 0 | 0 | 0 | 0 |
| Caspian Sea | 0 | 0 | 0 | 0 | 0 |
| Indian Ocean | 0 | 0 | 0 | 0 | 0 |
| Mediterranean Region | 1073.19337 | 0.0971339171 | 1073.09624 | 1073.2905 | 1.71167886e-11 |
| North Atlantic Ocean | 0.0971339171 | 1073.19337 | -1073.09624 | 1073.2905 | 2.09815595e-11 |
| North Pacific Ocean | 0 | 0 | 0 | 0 | 0 |
| South China and Easter Archipelagic Seas | 0 | 0 | 0 | 0 | 0 |
| South Pacific Ocean | 0 | 0 | 0 | 0 | 0 |
| Southern Atlantic Ocean | 0 | 0 | 0 | 0 | 0 |
| Southern Ocean | 0 | 0 | 0 | 0 | 0 |

### 07_local_conventions

| Region | Added km² | Removed km² | Net km² | Changed km² | Numerical uncertainty km² |
|---|---:|---:|---:|---:|---:|
| Arctic Ocean | 1.35669133e-09 | 144.559122 | -144.559122 | 144.559122 | 6.27439244e-12 |
| Baltic Sea | 0 | 0 | 0 | 0 | 0 |
| Caspian Sea | 0 | 0 | 0 | 0 | 0 |
| Indian Ocean | 134.47929 | 25.3049202 | 109.17437 | 159.78421 | 3.99187713e-12 |
| Mediterranean Region | 0 | 0 | 0 | 0 | 0 |
| North Atlantic Ocean | 144.559122 | 1.33955656e-09 | 144.559122 | 144.559122 | 5.5809621e-12 |
| North Pacific Ocean | 0.0135973015 | 70.1875085 | -70.1739112 | 70.2011058 | 1.65701084e-12 |
| South China and Easter Archipelagic Seas | 95.4924287 | 12.8439573 | 82.6484714 | 108.336386 | 2.91052107e-12 |
| South Pacific Ocean | 7.4377528e-13 | 121.64893 | -121.64893 | 121.64893 | 3.38095561e-12 |
| Southern Atlantic Ocean | 0 | 0 | 0 | 0 | 0 |
| Southern Ocean | 0 | 0 | 0 | 0 | 0 |

## Detached boundary-sliver diagnostic

Disconnected ocean polygon components smaller than 100 km² that touch another ocean (26 found):

| Area km² | Region | Touching | Representative lon, lat | Bounds |
|---:|---|---|---|---|
| 7.2381 | South China and Easter Archipelagic Seas | Indian Ocean | (131.0898, -8.1382) | (131.0772, -8.1515, 131.1259, -8.1226) |
| 6.3025 | South China and Easter Archipelagic Seas | Indian Ocean | (127.9578, -8.2322) | (127.8899, -8.2406, 127.9771, -8.2126) |
| 4.7406 | North Pacific Ocean | South China and Easter Archipelagic Seas | (125.5166, 3.5633) | (125.5021, 3.5362, 125.5210, 3.5901) |
| 4.1049 | North Atlantic Ocean | Arctic Ocean | (-1.4240, 60.5105) | (-1.4629, 60.5022, -1.3844, 60.5176) |
| 3.2591 | South China and Easter Archipelagic Seas | North Pacific Ocean | (130.5417, -0.0643) | (130.5293, -0.0727, 130.5649, -0.0576) |
| 3.0252 | North Atlantic Ocean | Arctic Ocean | (-7.3477, 62.1347) | (-7.3854, 62.1289, -7.3181, 62.1408) |
| 2.5501 | Arctic Ocean | North Atlantic Ocean | (-0.8484, 60.5814) | (-0.8705, 60.5748, -0.8206, 60.5883) |
| 2.4830 | North Atlantic Ocean | Arctic Ocean | (-7.2120, 62.0546) | (-7.2363, 62.0411, -7.1926, 62.0662) |
| 2.1262 | South China and Easter Archipelagic Seas | Indian Ocean | (131.9046, -7.1916) | (131.8854, -7.2029, 131.9103, -7.1690) |
| 1.8439 | North Atlantic Ocean | Arctic Ocean | (-7.1361, 62.0486) | (-7.1612, 62.0433, -7.1117, 62.0540) |
| 1.8395 | South China and Easter Archipelagic Seas | South Pacific Ocean | (131.3112, -0.3146) | (131.3070, -0.3204, 131.3278, -0.2983) |
| 1.5802 | North Pacific Ocean | South China and Easter Archipelagic Seas | (125.5788, 3.4321) | (125.5488, 3.4231, 125.5945, 3.4442) |
| 1.5702 | North Atlantic Ocean | Southern Atlantic Ocean | (-51.3262, -0.2308) | (-51.3327, -0.2464, -51.3093, -0.1990) |
| 1.2042 | South China and Easter Archipelagic Seas | Indian Ocean | (130.8971, -8.2590) | (130.8937, -8.2668, 130.9066, -8.2482) |
| 1.1230 | North Pacific Ocean | South China and Easter Archipelagic Seas | (122.6270, 10.7693) | (122.6182, 10.7623, 122.6514, 10.7851) |
| 1.0531 | North Atlantic Ocean | Arctic Ocean | (-7.1321, 62.1126) | (-7.1522, 62.1049, -7.1076, 62.1244) |
| 0.9425 | North Atlantic Ocean | Southern Atlantic Ocean | (6.5454, 0.0384) | (6.5396, 0.0329, 6.5535, 0.0439) |
| 0.7024 | South China and Easter Archipelagic Seas | Indian Ocean | (131.8985, -7.1086) | (131.8849, -7.1100, 131.9142, -7.1051) |
| 0.5225 | South China and Easter Archipelagic Seas | Indian Ocean | (131.8763, -7.1659) | (131.8430, -7.1673, 131.8825, -7.1618) |
| 0.2346 | South China and Easter Archipelagic Seas | Indian Ocean | (130.9424, -8.2370) | (130.9315, -8.2401, 130.9562, -8.2335) |
| 0.0649 | North Atlantic Ocean | Arctic Ocean | (-7.1944, 62.1411) | (-7.2001, 62.1371, -7.1814, 62.1427) |
| 0.0547 | South China and Easter Archipelagic Seas | Indian Ocean | (128.0538, -8.2282) | (128.0528, -8.2295, 128.0583, -8.2246) |
| 0.0527 | South China and Easter Archipelagic Seas | Indian Ocean | (128.9491, -8.2367) | (128.9460, -8.2375, 128.9519, -8.2360) |
| 0.0213 | South China and Easter Archipelagic Seas | Indian Ocean | (131.9225, -7.1054) | (131.9205, -7.1062, 131.9235, -7.1045) |
| 0.0023 | Southern Ocean | Southern Atlantic Ocean | (-67.2954, -55.7061) | (-67.3032, -55.7150, -67.2876, -55.6972) |
| 0.0003 | Southern Ocean | Southern Atlantic Ocean | (-67.2684, -55.7369) | (-67.2745, -55.7439, -67.2622, -55.7299) |

## Review atlas

Axes are longitude/latitude, not an equal-area map. The leftmost panel shows wider context with country coastlines and a dashed red zoom box. Grey in zoomed panels means outside the displayed ocean polygons, not necessarily land. Magenta includes label transfers and footprint differences. Fine slivers can be smaller than a pixel. All locations remain unapproved; inspect source names as well as geometry.

### 00: Boundary convention: Gibraltar

Bounds: `[-6.3, 35.6, -5.1, 36.4]`. Status: **unreviewed**.

Coarse source names: Alboran Sea, North Atlantic Ocean, Strait of Gibraltar.

![Location 00](figures/00.png)

### 01: Boundary convention: Shetland

Bounds: `[-1.563542, 60.35, -1.004739, 60.58]`. Status: **unreviewed**.

Coarse source names: North Atlantic Ocean, North Sea, Norwegian Sea.

![Location 01](figures/01.png)

### 02: Boundary convention: Sunda Strait

Bounds: `[105.130203, -6.78, 105.35, -6.51]`. Status: **unreviewed**.

Coarse source names: INDIAN OCEAN, Java Sea.

![Location 02](figures/02.png)

### 03: Boundary convention: SW Sumbawa

Bounds: `[116.82, -9.12, 117.02, -9.02]`. Status: **unreviewed**.

Coarse source names: Bali Sea, INDIAN OCEAN.

![Location 03](figures/03.png)

### 04: Boundary convention: Talaud Islands

Bounds: `[126.645531, 3.8, 126.939828, 4.35]`. Status: **unreviewed**.

Coarse source names: Molucca Sea, Philippine Sea.

![Location 04](figures/04.png)

### 05: Boundary convention: West Papua (Adi Island)

Bounds: `[133.31, -4.26346, 133.55, -3.7]`. Status: **unreviewed**.

Coarse source names: Arafura Sea, Ceram Sea.

![Location 05](figures/05.png)

### 06: Boundary convention: Tasmania South East Cape

Bounds: `[146.3, -43.75, 146.95, -43.45]`. Status: **unreviewed**.

Coarse source names: INDIAN OCEAN, SOUTH PACIFIC OCEAN (EAST), Tasman Sea.

![Location 06](figures/06.png)

### 07: Mapping fix: Smith Sound (B.C.)

Bounds: `[-128.6, 51.1, -126.6, 52.9]`. Status: **unreviewed**.

Coarse source names: Internal Canada (B.C.) Waters, North Pacific Ocean, Queen Charlotte Sound, Queen Charlotte Strait, Smith Sound.

![Location 07](figures/07.png)

### 08: Ambiguous gap

Bounds: `[-80.365357918541, -0.2207703524151039, -80.03697669199994, 0.21609453774338247]`. Status: **unreviewed**.

Coarse source names: North Pacific Ocean, South Pacific Ocean.

![Location 08](figures/08.png)

### 09: Ambiguous gap

Bounds: `[-68.73116164145947, -52.32418680331652, -68.63795322885056, -52.306908268999905]`. Status: **unreviewed**.

Coarse source names: Estrecho de Magellanes, South Atlantic Ocean.

![Location 09](figures/09.png)

### 10: Ambiguous gap

Bounds: `[-64.8183630732002, 60.2884766898991, -64.45886317697205, 60.407474579670634]`. Status: **unreviewed**.

Coarse source names: Davis Strait, Hudson Strait, Labrador Sea.

![Location 10](figures/10.png)

### 11: Ambiguous gap

Bounds: `[-64.47744706899994, 60.305241383892145, -64.40686418319078, 60.380782711778494]`. Status: **unreviewed**.

Coarse source names: Davis Strait, Labrador Sea.

![Location 11](figures/11.png)

### 12: Ambiguous gap

Bounds: `[-45.65019576646769, -60.55486419099992, -45.49932174739949, -60.52878360956686]`. Status: **unreviewed**.

Coarse source names: SOUTHERN OCEAN, South Atlantic Ocean.

![Location 12](figures/12.png)

### 13: Ambiguous gap

Bounds: `[-51.35845751457723, -0.2993128415780334, -51.34623189935231, -0.27436715961233704]`. Status: **unreviewed**.

Coarse source names: Amazon River.

![Location 13](figures/13.png)

### 14: Ambiguous gap

Bounds: `[-51.333204291279024, -0.2477850562342201, -51.309277663484046, -0.19896411458785052]`. Status: **unreviewed**.

Coarse source names: Amazon River, Canal do Norte.

![Location 14](figures/14.png)

### 15: Ambiguous gap

Bounds: `[-45.35269070174951, 60.15421672610888, -44.84447180899991, 60.47797272300005]`. Status: **unreviewed**.

Coarse source names: Davis Strait, Labrador Sea.

![Location 15](figures/15.png)

### 16: Ambiguous gap

Bounds: `[-28.507923956999946, 68.42341512291986, -28.397687623565222, 68.44757721600007]`. Status: **unreviewed**.

Coarse source names: Denmark Strait, Greenland Sea.

![Location 16](figures/16.png)

### 17: Ambiguous gap

Bounds: `[120.64970271929504, -10.224301364739416, 120.65493976209858, -10.22234954661923]`. Status: **unreviewed**.

Coarse source names: INDIAN OCEAN, Savu Sea.

![Location 17](figures/17.png)

### 18: Ambiguous gap

Bounds: `[121.41229420418706, 12.410542418573483, 121.41430222778372, 12.422474023069718]`. Status: **unreviewed**.

Coarse source names: Sibuyan Sea.

![Location 18](figures/18.png)

### 19: Ambiguous gap

Bounds: `[120.96321114493182, 13.716729876179151, 121.05347741000003, 13.783636786000045]`. Status: **unreviewed**.

Coarse source names: South China Sea, Tayabas Bay.

![Location 19](figures/19.png)

### 20: Ambiguous gap

Bounds: `[121.08051318491783, 25.056546996959817, 121.15092506928929, 25.08450778194485]`. Status: **unreviewed**.

Coarse source names: East China Sea, Taiwan Strait.

![Location 20](figures/20.png)

### 21: Ambiguous gap

Bounds: `[123.35596764400009, -10.59658329886272, 123.39907677357792, -10.541623616540322]`. Status: **unreviewed**.

Coarse source names: Savu Sea, Timor Sea.

![Location 21](figures/21.png)

### 22: Ambiguous gap

Bounds: `[123.39271927332102, 8.629828192000048, 123.43637129000001, 8.676736624265965]`. Status: **unreviewed**.

Coarse source names: Bohol Sea, Sulu Sea.

![Location 22](figures/22.png)

### 23: Ambiguous gap

Bounds: `[122.60925332351461, 10.754740514252042, 122.65139929634537, 10.78514685783854]`. Status: **unreviewed**.

Coarse source names: Sulu Sea, Visayan Sea.

![Location 23](figures/23.png)

### 24: Ambiguous gap

Bounds: `[130.2992468341448, -0.10678476399993997, 130.33628987627796, -0.08400652549910564]`. Status: **unreviewed**.

Coarse source names: Selat Dampier.

![Location 24](figures/24.png)

### 25: Ambiguous gap

Bounds: `[130.5397187548196, -0.07268645599992851, 130.5452328205108, -0.06815987916519445]`. Status: **unreviewed**.

Coarse source names: Selat Dampier.

![Location 25](figures/25.png)

### 26: Ambiguous gap

Bounds: `[131.30697379532063, -0.3203762903290799, 131.33240297462766, -0.297224113301836]`. Status: **unreviewed**.

Coarse source names: Selat Dampier, South Pacific Ocean.

![Location 26](figures/26.png)

### 27: Ambiguous gap

Bounds: `[131.1738793775465, -0.14119310443312924, 131.25740384421545, -0.10467676498170625]`. Status: **unreviewed**.

Coarse source names: South Pacific Ocean.

![Location 27](figures/27.png)

### 28: Ambiguous gap

Bounds: `[131.043793165, -0.07266685902977142, 131.10066255562725, -0.052617403738900684]`. Status: **unreviewed**.

Coarse source names: North Pacific Ocean, South Pacific Ocean.

![Location 28](figures/28.png)

