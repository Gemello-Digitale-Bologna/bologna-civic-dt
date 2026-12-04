# The card catalogue (beta)

What each card does in the model, and the values it uses — to be checked
with a domain expert before citizen-facing sessions, like every value in
`bologna_civic_dt/parameters.py` (indicative, not calibrated). Requirements
R50 and R51; the cards are in `bologna_civic_dt/cards.py`, their effects in
`layout.py` (what they place), `encode.py` (what they cost) and
`field_grid.py` (how they shade, cool and heat).

Every parameter has a real default: no "unknown" species. Cards saved by
earlier versions are converted when read (`cards.upgrade`): see the end.

## Categories and cards

| Category | Card | Placed as | What it places | Default parameters |
|---|---|---|---|---|
| Alberi e infrastruttura verde | Pianta un albero | point | a tree | Tiglio, crown 1 m |
| | Filare di alberi | line | a tree every `spacing` m where there's room | Tiglio, 8 m, crown 2 m |
| | Area alberata (was "Pianta un boschetto") | area | lawn and trees on a jittered grid, crowns up to 1.2 × spacing | Tiglio, 5 m |
| | Bosco ad evoluzione spontanea | area | unmown ground ("Bosco spontaneo"), young trees and shrubs about `spacing` m apart | 3 m (2–5) |
| | Prato | area | lawn | — |
| | Prato a sfalcio differenziato | area | meadow | — |
| | Pergola con verde rampicante | point | a pergola with climbing plants | medium |
| Permeabilità del suolo | Pavimentazione permeabile | area | the chosen material as ground cover | autobloccanti drenanti |
| Acqua e infrastruttura blu | Fontanella | point | a drinking fountain | — |
| | Fontana a raso | point | a ground-level fountain (jets on a stone disc) | medium |
| Attrattività dello spazio pubblico | Illuminazione, lungo un percorso | point, line | streetlights | (unchanged) |
| | Panchina, Chiosco | point | (unchanged) | — |
| | Pergola / gazebo | point | a wood or metal pergola | medium, wood |
| | Area giochi bambini | area | safety surfacing and plastic equipment, or a natural floor and timber equipment | plastic |
| | Area fitness / ritrovo giovani | area | sports surface and equipment (no audience option) | — |
| Elementi architettonici | Nuovo percorso | line | (unchanged) | ghiaia, 2 m |

## New values to check

**Bosco ad evoluzione spontanea.** Species mix (fixed): oak, elm, linden,
birch (`WILD_WOOD_SPECIES`); half the plants trees, half shrubs
(`WILD_WOOD_TREE_SHARE` 0.5); trees planted at 0.8 m crown; shrubs 2 m
high, 1.8 m wide, full size from the start. A tree's crown stops at twice
the spacing (`WILD_WOOD_CROWN_PER_SPACING`, 6 m at 3 m spacing) instead of
its species' size: otherwise a 3 m stand would count many times its area
in canopy, and so in CO₂.

**Area alberata.** Likewise, a tree's crown stops where it meets its
neighbours', with a little overlap: at 1.2 times the spacing
(`GROVE_CROWN_PER_SPACING`, 6 m at the default 5 m), so that the crowns
cover about 1.1 times the area. Before, a 5 m grove of lindens (10 m
crowns) counted three times its area in canopy. This lowers the CO₂ of
existing scenarios with an Area alberata, and their shade, once the trees
have grown. The Filare keeps its species' full crown: its trees crowd each
other along one line only.

**Ground in the sun** (felt temperature, °C added once fully heated /
constant evaporative cooling):

| Surface | Heat stored | Cooling | Used by |
|---|---|---|---|
| Grigliato erboso (new) | 1.0 | −0.3 | Pavimentazione permeabile |
| Calcestre | 2.0 (as gravel) | — | Pavimentazione permeabile |
| Area giochi naturale | 1.5 (as wood: chips) | — | Area giochi, natural |
| Pavimentazione antitrauma | 3.5 (rubber, unchanged) | — | Area giochi, plastic |

**Shade and cooling.** A green pergola's roof: in full leaf about 13% of
the sun through (as a tree crown), bare about 47% (the plain lattice: 50%);
leaf cooling under it as under a crown (−1 °C). Shrubs: small deciduous
crowns from 0.2 m to their height. A ground-level fountain cools like the
existing basin fountains (−2 °C at its edge, halving every 3 m, on warm
days), from a disc 2 / 3 / 4.5 m in radius (small / medium / large). A
drinking fountain cools nothing.

**Costs** (build / yearly upkeep):

| Item | Build | Upkeep |
|---|---|---|
| Trees: plane, elm, ginkgo, horse chestnut, cypress, pine (new) | 260, 220, 280, 240, 160, 200 € | 70, 60, 50, 65, 40, 45 € |
| Bosco spontaneo, all in | 30 €/m² | 0.5 €/m² |
| Grigliato erboso | 55 €/m² | 1.5 €/m² |
| Calcestre | 35 €/m² | 1.5 €/m² |
| Area giochi naturale (floor) | 60 €/m² | 5 €/m² |
| Fontanella | 3 500 € | 250 € |
| Fontana a raso, small / medium / large | 25 000 / 45 000 / 80 000 € | 1 500 / 2 500 / 4 000 € |
| Climbing plants on a pergola (on top of the pergola) | 1 200 € | 150 € |

The metal pergola costs as the wooden one.

**Inclusion** ("Spazio adatto a…"): green pergola and drinking fountain
count for everyone, a ground-level fountain for children.

## New indicator: Superficie permeabile

Share of the site whose cover lets rain into the soil: lawn, meadow,
wild wood, gravel, autobloccanti drenanti, grigliato erboso, calcestre,
natural play floor (`PERMEABLE_COVER_TYPES` in `indicators.py`). Ground no
cover describes (streets, the square's paving) counts as sealed, and a
path counts as the cover it crosses. A key indicator, after Superficie
verde.

## Cards saved by earlier versions

| Saved as | Read as |
|---|---|
| Cambia copertura del suolo: prato | Prato |
| … prato fiorito | Prato a sfalcio differenziato |
| … pavimentazione permeabile | Pavimentazione permeabile, autobloccanti drenanti |
| … bosco | Bosco ad evoluzione spontanea, 3 m (it now has trees) |
| Area giochi, any age range | Area giochi, plastic |
| Area fitness, any audience | Area fitness |
| Pergola | Pergola, wood |
| Any species "Sconosciuta" | Tiglio |
