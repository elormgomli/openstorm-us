> The author's verification checklist for v1.0.0, as completed on 20 October 2026. Counts in it are as of that date; current counts are in `LIMITATIONS.md`. Part 3 compared 13 records with the live records (12 matched); the Pontiac item had no record to check and the King County layer-count item was left blank.

# Your verification checklist: OpenStorm US v1.0

*Plain language: before anything goes public under your name, you check it. Every item names the exact file, the exact value we hold, and a link that opens the same record on the city's own server. Total time: about 2 hours, in one or two sittings. Tick each box and add the date. Generated 2026-10-18 with seed 20261015, so the picks are repeatable.*

*How to open a link: click it. A page from the city's ArcGIS server opens and shows one record as a table. Find the field named in the item and compare. If a link fails, the city may have changed its server since we downloaded on 2026-10-12; write that down, it is not your error.*

## Part 1: Make sure the results can be rebuilt (20 to 40 min, mostly waiting)

Pick one:

- [x] *(Not needed: Option B was used.)* **Option A, run it yourself.** Open the Windows Start menu, type `cmd`, press Enter, then paste these two lines:

  ```
  cd %USERPROFILE%\Documents\OpenStorm-US\openstorm-us
  py code\rebuild_from_backup.py
  ```

  It unpacks the saved downloads, rescores all 50 cities from scratch, and ends with `ALL HEADLINE NUMBERS MATCH`.
- [x] **Option B, ask Claude.** Done 2026-10-19: all 31 statistics and all 1,250 score cells match (`docs/REBUILD_2026-10-19.txt`). In a new chat, say: "Re-run the OpenStorm US reviewed scoring from the raw backup in Documents\OpenStorm-US and compare the headline numbers."

The headline numbers it must reproduce (from `report/stats.json`). *Final numbers after the 2026-10-20 open-conveyance rule: median overall 0.768, median pipe diameter 91%; all others unchanged. Rebuilt again from scratch on 2026-10-20: all statistics and all 1,250 score cells match (`docs/REBUILD_2026-10-20.txt`).*

- Publishers scored: **50** in 24 states; features scored: **1,926,458**
- Median overall score: **0.766**
- Top three: Sioux Falls, SD (0.829), San Jose, CA (0.821), Poway, CA (0.816)
- Median pipe coverage: material 91%, diameter 85%, install year 29%
- Cities publishing any pipe condition: **16 of 50**; any inspection date: **5 of 50**

## Part 2: Check the sources and their terms (15 min)

The sources are two public catalogs, the cities' own servers, and the Census list used to name each city:

- ArcGIS Hub catalog (most cities): https://hub.arcgis.com/search?q=storm%20sewer
- Socrata catalog (Austin, NYC, Gainesville and others): https://api.us.socrata.com/api/catalog/v1?q=storm%20sewer (opens as plain text, not a styled page; that is expected)
- US Census Gazetteer files, 2024 (official city and county names): https://www.census.gov/geographies/reference-files/time-series/geo/gazetteer-files.2024.html

- [x] Open the three links above. Each loads and is free to use without signing in.

Of the 50 cities, **2** state an open license for their storm layers, **4** state restrictions, and the rest state no terms. Check the 6 that state terms. Each link opens the city's catalog page; the terms are in the section called **Terms of Use** or **License** (scroll down; on Socrata pages look under **About this dataset**).

- [x] **King County, WA** (restricted): we read "King County data are made available with the understanding that they shall be used exclusively by the obtainer or his/her authorized agents. Digital products ma...". [Open the catalog page](https://www.arcgis.com/home/item.html?id=1fb67ecc51554bdbb3ad8f684dffa174) checked 2026-10-20
- [x] **La Mesa, CA** (restricted): we read "Use & Limitation City of La Mesa GIS data is provided “AS-IS” and for informational purposes only. While efforts are made to ensure accuracy, no warranty or gua...". [Open the catalog page](https://www.arcgis.com/home/item.html?id=362272db537e47ff831c018fb7b5199d) checked 2026-10-20
- [x] **Manatee County, FL** (restricted): we read "For general reference only, use of this feature class for design purposes is strictly prohibited.". [Open the catalog page](https://www.arcgis.com/home/item.html?id=156dd24f5b454eeb8c46436bbc48e089) checked 2026-10-20
- [x] **Newport News, VA** (restricted): we read "Public information data furnished by City of Newport News must be accepted and used by the recipient with the understanding that City of Newport News makes no w...". [Open the catalog page](https://www.arcgis.com/home/item.html?id=1ef5537959b0403db0cb793b67e403be) checked 2026-10-20
- [x] **Novi, MI** (restricted, corrected by Elorm 2026-10-20): we read "None, this data is licensed as public domain. This Data cannot be sold or used for marketing without the express written consent of the City of Novi, Michigan. ...". [Open the catalog page](https://www.arcgis.com/home/item.html?id=749e2152209048b6bb9360ae4b611e9e)  checked 2026-10-20
- [x] **Sioux Falls, SD** (open): we read "The City of Sioux Falls provides open data licensed under the Creative Commons Attribution 4.0 International License .". [Open the catalog page](https://www.arcgis.com/home/item.html?id=0894228718f2420d9221f662cb045799) checked 2026-10-20

Two catalog items picked at random from the 50 cities (seed 20261015). Each should still load and still show storm-drain data:

- [x] **King County, WA**, "CP13_Drain_KC": [catalog page](https://www.arcgis.com/home/item.html?id=5f4d36bd40ea4eae83a5ec0feea58566) · [service](https://services.arcgis.com/Ej0PsM5Aw677QF1W/arcgis/rest/services/CP13_Drain_copy/FeatureServer) checked 2026-10-20
- [x] **Minot, ND**, "Stormwater_System_Valves": [catalog page](https://www.arcgis.com/home/item.html?id=03e511f8760243f6b6c0c3cca9031bfe) · [service](https://maps.minotnd.org/server/rest/services/Stormwater_System_Valves/FeatureServer) checked 2026-10-20

The full text of every city's terms is in `data/processed/source_terms.csv`, column `terms_text`, if you want more.

## Part 3: Check rows by hand (45 to 60 min)

For each row: click the link, find the field named, and confirm the source value. Then confirm our value is the right reading of it.

**How to read the record page.** The link opens the city's own ArcGIS server. The top of the page is a long search form: ignore it. Scroll to the very bottom, or press **Ctrl+F** and type the field name. Under `# results: 1` the record is listed one line per field, as `FIELD_NAME: value`, for example `DRN_PIPE_MAT: 7` or `INST_DATE: 1/15/1958 12:00:00 AM`. Each item below tells you which field to find and what it should say.

- **Dates** show as month/day/year with a time; only the date matters. Some older servers show a date as a long number instead (for example `252460800000`): that is the same date stored as milliseconds since January 1, 1970. Where a date is involved, each item gives both forms, `1/1/1978` or `252460800000`; either one is a match.
- **Numbers that stand for words** (like material `7`) are explained on the layer's code list. Where this applies, the item says what the code means and gives a **code list** link: open it, press Ctrl+F, type the field name, and read the `Coded Values` after it, each written `[code: meaning]`. Long lists are shortened to `... 5 more ...`: click that to see the rest.
- **Our value** is the source value translated into the common schema (for example `RCP` stays RCP; `Concrete` becomes CONCRETE_CIP; a date becomes its year). Mark the item wrong if the translation is wrong, not only if the value differs.

**Five in Texas cities you know:**

- [x] **Waco, TX**, layer "Storm Drain", record OBJECTID 11929. `DRN_PIPE_MAT` should say `7` (code meaning "CONCRETE LINED CHANNEL") → our material **CONCRETE_CIP**; `INST_DATE` should say `1/15/1958` or `-377481600000` → our install year **1958**. [Open the record](https://services2.arcgis.com/oUXiR7ziAPAzGw6X/arcgis/rest/services/Storm_Drain_Line/FeatureServer/367/query?where=OBJECTID%3D11929&outFields=*&f=html) · [code list](https://services2.arcgis.com/oUXiR7ziAPAzGw6X/arcgis/rest/services/Storm_Drain_Line/FeatureServer/367?f=html) matches, checked 2026-10-20
- [x] **Tyler, TX**, layer "Stormwater Gravity Mains", record OBJECTID 17624. `DIAMETER` should say `18.0` → our diameter (in) **18.0**; `INSTALLDATE` should say `1/1/1978` or `252460800000` → our install year **1978**. [Open the record](https://gis.cityoftyler.net/arcgis/rest/services/LocalGovernmentSDE/Stormwater_Gravity_Mains/FeatureServer/0/query?where=OBJECTID%3D17624&outFields=*&f=html) matches, checked 2026-10-20
- [x] **Pflugerville, TX**, layer "Stormwater Line", record OBJECTID 238612. `Materials` should say `RCP` → our material **RCP**; `Size` should say `18` → our diameter (in) **18.0**; `Install_Date` should say `8/12/2020` or `1597190400000` → our install year **2020**. [Open the record](https://maps.pflugervilletx.gov/arcgis/rest/services/Streets/Stormwater_Line/FeatureServer/0/query?where=OBJECTID%3D238612&outFields=*&f=html) matches, checked 2026-10-20
- [x] **Round Rock, TX**, layer "Storm Sewer Lines", record OBJECTID 12562. `material` should say `RCP` → our material **RCP**; `diameter` should say `18` → our diameter (in) **18.0**; `condition` should say `GOOD` → our condition (1-5) **2**. [Open the record](https://services.arcgis.com/KaARkuoKF9vrGr3P/arcgis/rest/services/Storm_Sewer_Lines/FeatureServer/1/query?where=OBJECTID%3D12562&outFields=*&f=html) matches, checked 2026-10-20
- [x] **Grand Prairie, TX**, layer "Existing Storm Sewer", record OBJECTID 25388. `MATERIAL` should say `RCP` (code meaning "RCP") → our material **RCP**; `SIZE` should say `36` → our diameter (in) **36.0**; `YEAR_BUILT` should say `2011` → our install year **2011**. [Open the record](https://services2.arcgis.com/CqeHAxo0ujDIfHnl/arcgis/rest/services/Ditches/FeatureServer/13/query?where=OBJECTID%3D25388&outFields=*&f=html) · [code list](https://services2.arcgis.com/CqeHAxo0ujDIfHnl/arcgis/rest/services/Ditches/FeatureServer/13?f=html) matches, checked 2026-10-20

**Extreme values (the most likely to be errors):**

- Largest pipe diameter in the 50 cities:
  - [x] **King County, WA**, layer "Stormwater: Water Quality Swale", record OBJECTID 114. `Width` should say `20` → our diameter (in) **240.0**. [Open the record](https://services.arcgis.com/Ej0PsM5Aw677QF1W/arcgis/rest/services/SW_WQ_SWALE_LINE_2521/FeatureServer/0/query?where=OBJECTID%3D114&outFields=*&f=html)  **Did not match (Elorm 2026-10-20):** the swale width (20 ft) was scored as a 240 in pipe diameter. Fixed by the open-conveyance rule; diameter no longer applies to swales and channels. New largest pipe: Dublin OH "Storm Mains" record 153561, a 240 x 72 in concrete box culvert, checked against the live record by Claude.
- Oldest install year:
  - [x] **Waco, TX**, layer "Storm Drain", record OBJECTID 1360. `DRN_PIPE_MAT` should say `1` (code meaning "RCP") → our material **RCP**; `DRN_PIPE_SIZE` should say `36` → our diameter (in) **36.0**; `INST_DATE` should say `1/1/1852` or `-3723753600000` → our install year **1852**. [Open the record](https://services2.arcgis.com/oUXiR7ziAPAzGw6X/arcgis/rest/services/Storm_Drain_Line/FeatureServer/367/query?where=OBJECTID%3D1360&outFields=*&f=html) · [code list](https://services2.arcgis.com/oUXiR7ziAPAzGw6X/arcgis/rest/services/Storm_Drain_Line/FeatureServer/367?f=html) matches, checked 2026-10-20
- Newest install year:
  - [x] **Camarillo, CA**, layer "StormLines", record OBJECTID 7630. `MATERIAL` should say `HDPE` → our material **HDPE**; `INSTALLDATE` should say `3/11/2026` or `1773187200000` → our install year **2026**. [Open the record](https://services3.arcgis.com/EKquOdzev2aNwKyB/arcgis/rest/services/Storm_Drain_NexGen_3_View_Lines_for_2ndNature/FeatureServer/8/query?where=OBJECTID%3D7630&outFields=*&f=html) matches, checked 2026-10-20
- A pipe we rate condition 5 (failed):
  - [x] **Lawrence, KS**, layer "Stormwater Line", record OBJECTID 17. `material` should say `10` (code meaning "Corrugated Metal - CMP") → our material **CMP**; `diameter` should say `36` → our diameter (in) **36.0**; `condition` should say `544Z` → our condition (1-5) **5**. [Open the record](https://services.arcgis.com/8O9UlSTnqjKptoda/arcgis/rest/services/Stormwater/FeatureServer/3/query?where=OBJECTID%3D17&outFields=*&f=html) · [code list](https://services.arcgis.com/8O9UlSTnqjKptoda/arcgis/rest/services/Stormwater/FeatureServer/3?f=html) matches, checked 2026-10-20
- Largest pipe layer: **King County, WA**, "Stormwater: Closed Conveyance Components", we hold **116,638** pipes after rules. [Open the live count](https://services.arcgis.com/Ej0PsM5Aw677QF1W/arcgis/rest/services/SW_CONV_CLOSED_LINE_2508/FeatureServer/0/query?where=1%3D1&returnCountOnly=true&f=html). The live count should be the same or close (cities edit daily; ditch, duplicate and capped-layer rules explain any gap). ___

**Five random features (seed 20261015):**

- [x] **Perris, CA**, layer "Storm Water Pipes", record OBJECTID 3148. `MATERIAL` should say `Cast In Place Concrete (CIPP)` → our material **CONCRETE_CIP**; `DIAMETER` should say `54` → our diameter (in) **54.0**. [Open the record](https://services7.arcgis.com/LNp9QekVQ7pNnS4Q/arcgis/rest/services/Storm_Water_Pipes/FeatureServer/0/query?where=OBJECTID%3D3148&outFields=*&f=html) matches, checked 2026-10-20
- [x] **Pontiac, MI**: no pipe feature with two or more key values; nothing to check. matches, checked 2026-10-20
- [x] **Coos Bay, OR**, layer "STORM_LATERAL", record OBJECTID_1 1921. `MATERIAL` should say `CONC` → our material **CONCRETE_CIP**; `SIZE` should say `8"` → our diameter (in) **8.0**. [Open the record](https://services1.arcgis.com/1ImxIkTGl8I2AWzX/arcgis/rest/services/CITY_STORM/FeatureServer/6/query?where=OBJECTID_1%3D1921&outFields=*&f=html) matches, checked 2026-10-20
- [x] **Charleston County, SC**, layer "Folly_Beach_Pipes", record FID 113. `MATERIAL` should say `RCP` → our material **RCP**; `DIAMETER` should say `18` → our diameter (in) **18.0**; `INSTALL_DA` should say `2/1/1920` or `-1575244800000` → our install year **1920**. [Open the record](https://services.arcgis.com/jR9eNCjAkxwH2nLe/arcgis/rest/services/Folly_Beach_Stormwater_Pipes/FeatureServer/7/query?where=FID%3D113&outFields=*&f=html) matches, checked 2026-10-20
- [x] **Allentown, PA**, layer "Storm Mains", record OBJECTID 8362. `Main_Material1` should say `3` (code meaning "Reinforced Concrete") → our material **RCP**; `MAIN_DIAMETER` should say `15` → our diameter (in) **15.0**. [Open the record](https://services1.arcgis.com/WUqVDRuvIiIiH2Pl/arcgis/rest/services/CityStormMains/FeatureServer/0/query?where=OBJECTID%3D8362&outFields=*&f=html) · [code list](https://services1.arcgis.com/WUqVDRuvIiIiH2Pl/arcgis/rest/services/CityStormMains/FeatureServer/0?f=html) matches, checked 2026-10-20

## Part 4: Field mappings, the field-by-field QA sample (30 to 45 min)

You accepted the drafted mappings in bulk on 2026-10-15. This sample is your by-hand check of that decision: 6 random accepted mappings for each key attribute, each in a different city. For each, ask: does this source field really hold that attribute, and are the example values read correctly? Mark **right** or **wrong**. If more than 2 of the 30 are wrong, tell Claude; the mapping rules get fixed and rerun before release.

**Material:**

- [x] **Minot, ND**, manhole field `WALLMAT` (alias "Wall Material") → material. Examples: `RCP` ("Reinforced Concrete") → RCP, `RCP` ("Reinforced Concrete") → RCP, `RCP` ("Reinforced Concrete") → RCP. **right** (Elorm 2026-10-20)
- [x] **Spring Hill, TN**, pipe field `Material` → material. Examples: `PVC` → PVC, `PVC` → PVC, `DIP` → DIP. **right** (Elorm 2026-10-20)
- [x] **Novi, MI**, manhole field `WALLMAT` (alias "Wall Material") → material. Examples: `CMP` ("Corrugated Metal") → CMP, `CMP` ("Corrugated Metal") → CMP, `CMP` ("Corrugated Metal") → CMP. **right** (Elorm 2026-10-20)
- [x] **Newport News, VA**, pipe field `MATERIAL` (alias "Material") → material. Examples: `Concrete` → CONCRETE_CIP, `Reinforced Concrete` → RCP, `Reinforced Concrete` → RCP. **right** (Elorm 2026-10-20)
- [x] **Topeka, KS**, inlet field `MATERIAL` (alias "Material") → material. Examples: `CIP` ("Cast In Place") → CONCRETE_CIP, `CIP` ("Cast In Place") → CONCRETE_CIP, `CIP` ("Cast In Place") → CONCRETE_CIP. **right** (Elorm 2026-10-20)
- [x] **Napa, CA**, pipe field `PipeMaterial` (alias "PIPE MATERIAL") → material. Examples: `RCP` ("Reinforced Concrete Pipe") → RCP, `RCP` ("Reinforced Concrete Pipe") → RCP, `RCP` ("Reinforced Concrete Pipe") → RCP. **right** (Elorm 2026-10-20)

**Diameter (in):**

- [x] **Waco, TX**, pipe field `DRN_PIPE_SIZE` → diameter (in). Examples: `18` → 18.0, `24` → 24.0, `30` → 30.0. **right** (Elorm 2026-10-20)
- [x] **Doraville, GA**, pipe field `RISE_1` (alias "RISE") → diameter (in). Examples: `21` → 21.0, `36` → 36.0, `42` → 42.0. **right** (Elorm 2026-10-20)
- [x] **King County, WA**, pipe field `Height` (alias "Height (ft)") → diameter (in). Examples: `1` → 12.0, `2` → 24.0, `4` → 48.0. **right** (Elorm 2026-10-20)
- [x] **Round Rock, TX**, pipe field `SIZE_WIDTH` → diameter (in). Examples: `5.0` → 5.0, `108.0` → 108.0, `72.0` → 72.0. **right** (Elorm 2026-10-20)
- [x] **Norman, OK**, pipe field `DIAMETER` → diameter (in). Examples: `0` → missing, `0` → missing, `0` → missing. **right** (Elorm 2026-10-20)
- [x] **Addison, TX**, pipe field `Size_2` → diameter (in). Examples: `18` → 18.0, `12` → 12.0, `18` → 18.0. **right** (Elorm 2026-10-20)

**Install year:**

- [x] **Round Rock, TX**, pipe field `installdate` (alias "Install Date") → install year. Examples: no filled values in this layer. **right** (Elorm 2026-10-20)
- [x] **Minot, ND**, detention_basin field `INSTALLDATE` (alias "Install Date") → install year. Examples: no filled values in this layer. **right** (Elorm 2026-10-20)
- [x] **Pflugerville, TX**, manhole field `Install_Date` (alias "Install Date") → install year. Examples: `6/19/2019` or `1560902400000` → 2019, `8/14/2019` or `1565740800000` → 2019, `8/14/2019` or `1565740800000` → 2019. **right** (Elorm 2026-10-20)
- [x] **Dublin, OH**, inlet field `InstallDate` → install year. Examples: `7/3/2002` or `1025668800000` → 2002, `3/24/2005` or `1111640400000` → 2005, `3/24/2005` or `1111640400000` → 2005. **right** (Elorm 2026-10-20)
- [x] **Pueblo, CO**, pipe field `YR_INSTALLED` (alias "Year Installed:") → install year. Examples: `1982` → 1982, `2025` → 2025. **right** (Elorm 2026-10-20)
- [x] **Novi, MI**, pipe field `INSTALLDATE` (alias "Install Date") → install year. Examples: no filled values in this layer. **right** (Elorm 2026-10-20)

**Condition (1-5):**

- [x] **Rocky Mount, NC**, manhole field `CONDITION` → condition (1-5). Examples: `Good` ("Good") → 2, `Good` ("Good") → 2, `Good` ("Good") → 2. **right** (Elorm 2026-10-20)
- [x] **Tampa, FL**, pipe field `CONDITION` (alias "Condition") → condition (1-5). Examples: `Unknown` ("Unknown") → missing, `Unknown` ("Unknown") → missing, `Unknown` ("Unknown") → missing. **right** (Elorm 2026-10-20)
- [x] **Norman, OK**, manhole field `CONDASSESS` (alias "CONDITION") → condition (1-5). Examples: `good` ("good") → 2, `good` ("good") → 2, `good` ("good") → 2. **right** (Elorm 2026-10-20)
- [x] **Sioux Falls, SD**, manhole field `Condition` → condition (1-5). Examples: no filled values in this layer. **right** (Elorm 2026-10-20)
- [x] **Novi, MI**, outfall field `CONDITION` (alias "Condition") → condition (1-5). Examples: no filled values in this layer. **right** (Elorm 2026-10-20)
- [x] **Round Rock, TX**, pipe field `condition` (alias "Condition") → condition (1-5). Examples: `GOOD` → 2, `GOOD` → 2, `GOOD` → 2. **right** (Elorm 2026-10-20)

**Last inspection:**

- [x] **Norman, OK**, pipe field `Inspection_Date` (alias "Inspection Date") → last inspection. Examples: no filled values in this layer. **right** (Elorm 2026-10-20)
- [x] **King County, WA**, pipe field `CCTVInspectionDate` (alias "Most Recent CCTV Inspection") → last inspection. Examples: `11/27/2024` or `1732665600000` → 2024-11-27, `9/22/2021` or `1632268800000` → 2021-09-22, `11/27/2024` or `1732665600000` → 2024-11-27. **right** (Elorm 2026-10-20)
- [x] **Sioux Falls, SD**, inlet field `INSPECTDATE` → last inspection. Examples: `2005` → 2005-01-01, `2005` → 2005-01-01, `2005` → 2005-01-01. **right** (Elorm 2026-10-20)
- [x] **Newport News, VA**, manhole field `INSPDATE` (alias "Inspection Date") → last inspection. Examples: no filled values in this layer. **right** (Elorm 2026-10-20)
- [x] **Manatee County, FL**, inlet field `DATE_INSPECTED` → last inspection. Examples: no filled values in this layer. **right** (Elorm 2026-10-20)
- [x] **Doraville, GA**, pipe field `LastInsepction` → last inspection. Examples: `7/25/2019` or `1564012800000` → 2019-07-25, `7/25/2019` or `1564012800000` → 2019-07-25, `12/11/2019` or `1576022400000` → 2019-12-11. **right** (Elorm 2026-10-20)

Also skim these two short lists (10 min):

- [x] `docs/DATA_PATTERN_MAPPINGS.csv`: 29 mappings made from what the values are, not the field name (for example Spokane `PipeType` = DIP, PVC, RCP → material). Strike any you disagree with in the `elorm_decision` column.
- [x] `docs/AUTO_CHECK_FLAGS.csv`: 64 mappings the data check refused, plus 11 accepted with a duplicate-ID warning. Nothing to do unless one looks wrongly refused.

## Part 5: Your decisions (10 min)

- [x] **What the Zenodo dataset contains.** Only 2 of 50 cities state an open license. Option A (recommended): publish the census, schema, crosswalk, value maps, scores, QA report and the scripts that rebuild the harmonized data from each city's live server, but no copies of the cities' features. Fully safe, and anyone can still rebuild everything. Option B: also include harmonized feature copies for the 2 open-licensed cities. Your choice: **A** (2026-10-19)
- [x] **Provisional scores for the other ~520 publishers.** Recommended: leave them out of v1.0 (they are not reviewed) and release them in v1.1 after review. Alternative: include them, labeled provisional. Your choice: **leave out of v1.0, release in v1.1** (2026-10-19)
- [x] **Round Rock TX condition scale (-3 to 6).** Recommended: leave unscored in v1.0. Your choice: **leave unscored** (2026-10-19)
- [x] **The plan's wording.** Your plan says you do "the field-by-field QA". After Part 4, that is accurate as "field-by-field QA on a random sample, with automated checks on every mapping". Keep the plan as written only if you would rather review all 1,769 mappings. Your choice: **field-by-field QA on a random sample, with automated checks on every mapping** (2026-10-19)

## Part 6: Before it goes public (20 to 30 min)

- [x] Your name, ORCID and affiliation are correct in `AUTHORS.json`: Elorm Adjoa Gomli, 0009-0004-8796-1214, Independent Researcher, Arlington, TX (2026-10-19).
- [x] *(Done 2026-10-21: your summary is in `docs/SUMMARY.md` and used word for word.)* The README summary paragraph and the Zenodo description are rewritten in your own words (Claude can do this with you line by line).
- [x] You have read `docs/LIMITATIONS.md` and `docs/DECISIONS.md` and agree with them. *(Elorm, 2026-10-21)*
- [x] Draft stamps removed and the publish gate passes (Claude does this after you approve). Done 2026-10-23: gate clear on the final package.
- [x] Evidence log row written on release day. Done 2026-10-23: OpenStorm-US/EVIDENCE_LOG.csv.

**When every box is ticked, reply to Claude in your own words that you have checked the package and approve publishing.**
