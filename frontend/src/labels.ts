import type { FrontendPack, Pair } from "civic-engagement";

// Italian and English names, and colours, of the urban domain's codes (see
// the core's i18n/labels.ts and pack.ts).

const SPECIES: Record<string, Pair> = {
  oak: ["Quercia", "Oak"],
  birch: ["Betulla", "Birch"],
  linden: ["Tiglio", "Linden"],
  plane: ["Platano", "Plane"],
  elm: ["Olmo", "Elm"],
  ginkgo: ["Ginkgo", "Ginkgo"],
  horse_chestnut: ["Ippocastano", "Horse chestnut"],
  cypress: ["Cipresso", "Cypress"],
  pine: ["Pino", "Pine"],
  unknown: ["Sconosciuta", "Unknown"],
};

// Paths', paving's and pergolas' materials.
const MATERIALS: Record<string, Pair> = {
  paving: ["Pavimentazione", "Paving"],
  gravel: ["Ghiaia", "Gravel"],
  permeable_paving: ["Autobloccanti drenanti", "Permeable interlocking pavers"],
  grass_pavers: ["Grigliato erboso", "Grass pavers"],
  stabilized_gravel: ["Calcestre", "Stabilised gravel"],
  wood: ["Legno", "Wood"],
  metal: ["Metallo", "Metal"],
};

/** In the space use chart's stacking order. Also the colour key of that
 * chart, in the Indicators tab. */
export const COVER_TYPES: FrontendPack["coverTypes"] = {
  paving: { label: ["Pavimentazione", "Paving"], color: "#c9c6bd" },
  gravel: { label: ["Ghiaia", "Gravel"], color: "#bdb6a8" },
  stabilized_gravel: { label: ["Calcestre", "Stabilised gravel"], color: "#d8c9a8" },
  permeable_paving: { label: ["Autobloccanti drenanti", "Permeable interlocking pavers"], color: "#b7c2b0" },
  grass_pavers: { label: ["Grigliato erboso", "Grass pavers"], color: "#a9c48f" },
  lawn: { label: ["Prato", "Lawn"], color: "#9bc27c" },
  meadow: { label: ["Prato a sfalcio differenziato", "Differentiated-mowing meadow"], color: "#c3cf6e" },
  wood: { label: ["Bosco spontaneo", "Self-evolving woodland"], color: "#4f7942" },
  water: { label: ["Acqua", "Water"], color: "#7fb3d5" },
  playground_surface: { label: ["Pavimentazione antitrauma", "Safety surfacing"], color: "#e3a0b5" },
  natural_playground_surface: { label: ["Area giochi naturale", "Natural play surface"], color: "#c7a77c" },
  sport_surface: { label: ["Pavimentazione sportiva", "Sports surface"], color: "#8fc4c4" },
};

/** In the card palette's order; the colours double as the category's visual
 * identity across the palette, the placed-intervention list, the map markers
 * and the 3D placards. */
export const CARD_CATEGORIES: FrontendPack["cardCategories"] = [
  { id: "verde", label: ["Alberi e infrastruttura verde", "Trees and green infrastructure"], color: "#2e6b1f" },
  { id: "permeabilita", label: ["Permeabilità del suolo", "Soil permeability"], color: "#8a6d3b" },
  { id: "acqua", label: ["Acqua e infrastruttura blu", "Water and blue infrastructure"], color: "#2f7fb3" },
  { id: "attrattivita", label: ["Attrattività dello spazio pubblico", "Appeal of the public space"], color: "#c9752f" },
  { id: "elementi_architettonici", label: ["Elementi architettonici", "Built elements"], color: "#5b6472" },
];

// Pergolas' and ground-level fountains' sizes.
const SIZES: Record<string, Pair> = {
  small: ["Piccola", "Small"],
  medium: ["Media", "Medium"],
  large: ["Grande", "Large"],
};

const PLAYGROUND_STYLES: Record<string, Pair> = {
  plastic: ["Materiali plastici, pavimento antitrauma", "Plastic equipment, safety surfacing"],
  natural: ["Naturale, pavimento naturale", "Natural, natural ground"],
};

const AGE_CLASSES: Record<string, Pair> = {
  sapling: ["Plantina", "Sapling"],
  young: ["Giovane", "Young"],
  mature: ["Maturo", "Mature"],
  veteran: ["Veterano", "Veteran"],
};

export const LABELS: FrontendPack["labels"] = {
  options: {
    species: SPECIES,
    material: MATERIALS,
    cover_type: Object.fromEntries(Object.entries(COVER_TYPES).map(([code, cover]) => [code, cover.label])),
    size: SIZES,
    style: PLAYGROUND_STYLES,
  },
  species: SPECIES,
  ageClasses: AGE_CLASSES,
};
