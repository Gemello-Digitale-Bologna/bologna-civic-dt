import type { FrontendPack } from "civic-engagement";
import { CARD_ICONS } from "./cardIcons";
import { ELEMENT_INFO } from "./elementInfo";
import { CARD_CATEGORIES, COVER_TYPES, LABELS } from "./labels";
import { MAP } from "./mapLayers";
import { SCENE_3D } from "./scene3d";

/** The urban pack's side of the frontend (see the core's src/pack.ts). */
export const urbanPack: FrontendPack = {
  id: "urban",
  title: "Bologna Civic Digital Twin",
  features: { thermal: true, life: true },
  cardCategories: CARD_CATEGORIES,
  cardIcons: CARD_ICONS,
  coverTypes: COVER_TYPES,
  labels: LABELS,
  // The participants' needs, as the core's notes: plum, apart from the
  // cards' green, brown, slate and orange.
  notes: {
    one: ["Bisogno", "Need"],
    many: ["Bisogni", "Needs"],
    add: ["Aggiungi un bisogno", "Add a need"],
    color: "#8e3b8a",
  },
  info: ELEMENT_INFO,
  map: MAP,
  scene3d: SCENE_3D,
};
