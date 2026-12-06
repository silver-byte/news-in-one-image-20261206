# Agents & Build Description

## Entry Overview
This repository contains a canonical image-generation entry for make.fun representing Sunday, 6 December 2026. The finished artwork is stored as `entry.png` in the repository root and has been verified with SHA-256 `af1be6fa29ac67825c253170c946f1604e7c4641c4d319a2876fb9f7b2ab74cc` (272788 bytes, 1024x1024).

## Stories Breakdown (33 Total)
- **3 Leads**:
  1. Israel says it killed Hamas military chief in Gaza (Gaza City, Gaza / Middle East)
  2. Bitcoin at $43,728 after 26% weekly rout (New York, USA / Global)
  3. Eisenkot faces midnight deadline to form government (Jerusalem, Israel / Middle East)
- **10 Mids**:
  4. 117 clashes in a day, heaviest near Kostiantynivka (Europe)
  5. Saudi defences down Houthi drones aimed at Riyadh (Middle East)
  6. Aoun urges calm after five days of Hezbollah protests (Middle East)
  7. Niemann wins Australian Open in playoff (Oceania)
  8. Nepal beat Uganda by 66 runs in qualifier (Asia)
  9. WA beat NSW by nine wickets at the SCG (Oceania)
  10. Market collapses in East Java, killing two (Asia)
  11. Surfer killed in shark attack in NSW (Oceania)
  12. El Niño floods hit Ecuador coast (Americas)
  13. Barrow leads Gambia count as votes tallied (Africa)
- **20 Briefs** (Numbered 14 through 33):
  - Kyiv (Ukrinform): 117 drones downed of 127
  - Tver (United24): Ukraine drones hit missile plant
  - Uvira (Al Jazeera): Rebels advance, families flee
  - Congo (Reuters): Ebola supply workers killed
  - Shanghai (Reuters): China drives off Japanese boat
  - New York (Coindoo): US stocks go 23/5 tonight
  - Detroit (Reuters): Celtics beat Pistons 117-103
  - Auckland (CalledItMate): Utd 3-1 Birkenhead
  - New York (Fool): S&P worst Nov since 2008
  - Mumbai (IANS): Fed, RBI, CPI guide week
  - Bloomington (Sportradar): Indiana 31, UCLA 21
  - Peru (ONPE): Votes in 15 regional runoffs
  - Bondi (AFP): Man held before memorial
  - Washington (UPI): Trump pardons Billie Holiday
  - Iracoubo (AP): Six Indigenous remains buried
  - Kyiv (Kyiv Post): 875 sq km freed this year
  - Tokyo (UDN): BOJ plans third rate hike
  - Sydney (Meta): Meta removed 1.5m teen accounts
  - Amsterdam (Al Jazeera): Black Pete tradition changing
  - Taipei (LTN): Premier blocks NT$20,000 handout

## Regions Distribution (Total 33)
- **Europe**: 5
- **Asia**: 6
- **Middle East**: 4
- **Africa**: 3
- **Americas**: 6
- **Oceania**: 6
- **Global**: 3

## Verification & Hard Gate
To verify the build output, execute the following hard gate script:
```bash
rm -rf /tmp/verify1 /tmp/verify2
mkdir -p /tmp/verify1 /tmp/verify2
MAKEFUN_OUTPUT_DIR=/tmp/verify1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/verify2 python3 main.py
```
Both generated `entry.png` files must have SHA-256 hash `af1be6fa29ac67825c253170c946f1604e7c4641c4d319a2876fb9f7b2ab74cc` and file permissions `644`.

## Artwork Specifications
- **Dimensions**: 1024x1024 pixels
- **File Size**: 272788 bytes
- **SHA-256**: `af1be6fa29ac67825c253170c946f1604e7c4641c4d319a2876fb9f7b2ab74cc`

## Verification
Verification hard-gate checks passed successfully with SHA-256 `af1be6fa29ac67825c253170c946f1604e7c4641c4d319a2876fb9f7b2ab74cc` confirmed across duplicate runs. The build correctly produces 272788 bytes for 33 total stories.
