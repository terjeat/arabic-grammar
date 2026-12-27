# Classical Arabic Grammar Architecture (معمارية الإعراب المنهجية — v2.0)

## 1. Core Architectural Vision
An independent, top-down RTL system architecture for classical Arabic syntax (*naḥw*), built for manuscript editing (*taḥqīq*) and structured study.
- **Zero external book references** (no citations to *Qaṭr al-Nadā*, al-Ghalāyīnī, etc.).
- **Not a mind map:** A deterministic 6-stage RTL System Architecture Diagram (circuit/pipeline blueprint with a cross-cutting bus and a recursion loop).

## 2. The Audited 6-Stage Pipeline (Right → Left)
1. **Stage 1 — آلة الإعراب والبناء** (*outside* the clause frame): Word-level inflection mechanics before syntactic assignment.
   - `s1_murab`: Strict 3-way partition (**١. الأسماء / ٢. الأفعال / ٣. الحروف**), splitting Nouns into **البناء اللازم** vs. **البناء العارض** (nesting the 4-state diagnostic table for **«قبلُ وبعدُ» والغايات** inside *al-bināʾ al-ʿāriḍ*, with cross-pointers to *al-munādā* and *ism lā*).
   - `s1_signs`: 4 primary signs + 7 secondary sign domains (with full conditions & *mulḥaqāt*).
   - `s1_taqdir`: *Taʿadhdhur*, *thiql*, and *ishtighāl al-maḥall* (*yāʾ al-mutakallim*, extra prepositions, *ḥikāya*).
   - `s1_mamnu`: 1-cause & 2-cause *mamnūʿ min al-ṣarf*, return to *kasra*, and defective plurals (*jawārin*).
   - `s1_mahall`: Local inflection + *maṣdar muʾawwal* (all 5 *ḥurūf maṣdariyya*).
2. **Stage 2 — النواة الإسنادية (العمدة)**:
   - Symmetrical 3-module core: `s2_musnad_ilayhi` (فاعل / نائب فاعل / مبتدأ + مسوّغات النكرة), `s2_musnad` (فعل تام / اسم فعل / خبر وتعدّده), and `s2_shibh_fil` (governing *maṣdar* & participles: اسم الفاعل، صيغ المبالغة، اسم المفعول، الصفة المشبّهة، أفعل التفضيل).
   - **Audited Routing:** Top solid bypass (`2 → 4`) covers **both verbal clauses and bare nominal clauses (الجملة الفعلية + الاسمية المجرّدة)**; middle dashed gate (`2 → 3 → 4`) handles nominal clauses with a *nāsikh*.
3. **Stage 3 — النواسخ (تعديل اختياري للاسمية)**:
   - `s3_kana`: *Kāna* (including *kāna al-tāmma* returning to Stage 2), *kāda* (with 4-tier *an*-coupling table), and *laysa* sisters.
   - `s3_inna`: *Inna* sisters (including *kasr/fatḥ hamzat inna* and *takhfīf*) + *lā al-nāfiya lil-jins* (5 conditions + 3 *ism* states).
   - `s3_zanna`: *Afʿāl al-qulūb wa-l-taḥwīl* (*ilghāʾ* vs. *taʿlīq*) + 3-object verbs (*aʿlama/arā*).
4. **Stage 4 — المكمّلات والقيود (الفضلة والجر)**:
   - Visually divided into **أ. المنصوبات (الفضلة)** (`s4_mafail`, `s4_hal_tamyiz` including numbers & *kam*, `s4_mahdhuf` covering *nidāʾ/ikhtiṣāṣ/taḥdhīr/ighrāʾ*) and **ب. المجرورات** (`s4_jar` with *taʿalluq* rules & extra prepositions, `s4_idafa` comparing *maʿnawiyya* vs. *lafẓiyya* + *mulāzim lil-iḍāfa*).
5. **Stage 5 — التوابع (اللاحقات الإعرابية)**:
   - Horizontal bus underneath Stages 2–4 with upward orthogonal taps and explicit classical ordering (**نعت ← عطف بيان ← توكيد ← بدل ← عطف نسق**): `s5_nat`, `s5_tawkid`, `s5_badal`, `s5_atf` (with the diagnostic distinction between *ʿaṭf bayān* and *badal*).
6. **Stage 6 — التركيب الكلي وأحكام الجمل**:
   - Outer wrapper framing Stages 2–5 + bottom router strip (`s6_connectors` including the 7 *fāʾ al-jazāʾ* triggers + *qasam/madḥ/taʿajjub*, `s6_mahall`, `s6_no_mahall`, `s6_conflicts` including *taqdīm/taʾkhīr*, obligatory *ḥadhf*, *ishtighāl*, and *tanāzuʿ*).
   - **Audited Recursion Loop:** Exits the Stage 6 router cleanly on the left and taps into **Stages 5, 4, 3, and 2** (matching all 7 *maḥall al-jumal* slots, including adjectival & coordinated clauses in Stage 5).
   - **Exit Path:** Leaves the Stage 6 frame cleanly to the left for the 7 *lā maḥalla lahā* clauses.

## 3. UI, Rendering & Navigation Invariants
- **Pure 2-Level UI:** Zero 3rd-level drill-down buttons. Clicking any of the 24 Level-2 modules renders all categories, mini-tables, diagnostic callouts, cross-stage pointer chips, and vocalized examples inline in the collapsible `465px` side panel.
- **Native SVG & Export:** Pure native SVG (`1600×930`), all `<text>` labels use `text-anchor="middle"` for universal RTL SVG compatibility, plus 1:1 standalone `.svg` export.
- **Navigation Engine:** 1:1 pixel-space `#viewport-transform`, drag-anywhere pointer capture (6px threshold), 2-finger pinch zoom, trackpad-safe pan-on-scroll with 1-click toggle to zoom-on-scroll, Quick-Jump Stage Bar, keyboard shortcuts (`+`, `-`, `0`, Arrow keys), dual SVG/Cards view, and deep diacritic-insensitive Arabic search.

## 4. Recommended Next Steps in Antigravity
1. Split `GRAMMAR_DATA` into `data/grammar.json` + a tiny build script to bundle back into a single shareable `.html`.
2. Add a Playwright/Chromium script to generate a crisp 2-page print/iPhone PDF (Page 1: vector blueprint; Page 2: structured reference tables).
3. Optional static hosting (e.g., GitHub Pages) for mobile Safari interactivity.
