import type { IconShape } from "civic-engagement";

/** Each urban card's icon, on a 24x24 grid (see the core's
 * ui/cardIconShapes.ts). */
export const CARD_ICONS: Record<string, IconShape[]> = {
  plant_tree: [
    { kind: "line", x1: 12, y1: 21, x2: 12, y2: 14 },
    { kind: "circle", cx: 12, cy: 9, r: 6 },
  ],
  plant_grove: [
    { kind: "line", x1: 7, y1: 21, x2: 7, y2: 15 },
    { kind: "circle", cx: 7, cy: 11, r: 4.2 },
    { kind: "line", x1: 17, y1: 21, x2: 17, y2: 16 },
    { kind: "circle", cx: 17, cy: 12, r: 3.6 },
  ],
  new_path: [
    { kind: "path", d: "M4 20c3-4 3-8 0-12s0-6 3-4.5" },
    { kind: "path", d: "M9 21c3-4 3-8 0-12s0-6 3-4.5", dash: [2.2, 2.2] },
  ],
  // Trees of several sizes, a shrub between them.
  plant_wild_wood: [
    { kind: "line", x1: 6, y1: 21, x2: 6, y2: 14 },
    { kind: "circle", cx: 6, cy: 10, r: 4 },
    { kind: "line", x1: 17, y1: 21, x2: 17, y2: 12 },
    { kind: "circle", cx: 17, cy: 7.5, r: 4.5 },
    { kind: "path", d: "M8.5 21c0-3 2-4.5 3.5-4.5s3.5 1.5 3.5 4.5" },
  ],
  // Short grass blades over the ground.
  plant_lawn: [
    { kind: "line", x1: 3, y1: 20, x2: 21, y2: 20 },
    { kind: "path", d: "M5 20l-1-5M8 20l1-6M11 20l-1-4M14 20l1-6M17 20l-1-5M20 20l1-4" },
  ],
  // Tall grass with flowers.
  plant_meadow: [
    { kind: "line", x1: 3, y1: 20, x2: 21, y2: 20 },
    { kind: "path", d: "M6 20V10M12 20V7M18 20V11M9 20l-1-6M15 20l1-5" },
    { kind: "circle", cx: 6, cy: 8, r: 2 },
    { kind: "circle", cx: 12, cy: 5, r: 2 },
    { kind: "circle", cx: 18, cy: 9, r: 2 },
  ],
  // A pergola with leaves on its roof.
  add_green_pergola: [
    { kind: "line", x1: 6, y1: 9, x2: 6, y2: 20 },
    { kind: "line", x1: 18, y1: 9, x2: 18, y2: 20 },
    { kind: "line", x1: 4, y1: 9, x2: 20, y2: 9 },
    { kind: "circle", cx: 7, cy: 6, r: 2.5 },
    { kind: "circle", cx: 12, cy: 5, r: 2.8 },
    { kind: "circle", cx: 17, cy: 6, r: 2.5 },
    { kind: "path", d: "M6 12c1.5 1 1.5 2.5 0 3.5M18 12c-1.5 1-1.5 2.5 0 3.5" },
  ],
  // Paving blocks with gaps the rain goes through.
  permeable_paving: [
    { kind: "rect", x: 3, y: 4, w: 7.5, h: 7.5, rx: 1 },
    { kind: "rect", x: 13.5, y: 4, w: 7.5, h: 7.5, rx: 1 },
    { kind: "rect", x: 3, y: 14.5, w: 7.5, h: 7.5, rx: 1 },
    { kind: "rect", x: 13.5, y: 14.5, w: 7.5, h: 7.5, rx: 1 },
    { kind: "path", d: "M12 2v2M12 12.5v1.5M12 22v0.5", dash: [1, 1.5] },
  ],
  // A post with its spout and the water's arc.
  add_drinking_fountain: [
    { kind: "rect", x: 7, y: 8, w: 5, h: 13, rx: 1 },
    { kind: "line", x1: 5, y1: 21, x2: 14, y2: 21 },
    { kind: "line", x1: 12, y1: 10, x2: 14.5, y2: 10 },
    { kind: "path", d: "M14.5 10c2.5 0 4 2.5 4 6", dash: [1.5, 1.5] },
  ],
  // Jets rising from the paving.
  add_splash_fountain: [
    { kind: "line", x1: 2, y1: 21, x2: 22, y2: 21 },
    { kind: "path", d: "M6 21V12M12 21V6M18 21V12" },
    { kind: "path", d: "M4 13c1-2 3-2 4 0M10 7.5c1-2.5 3-2.5 4 0M16 13c1-2 3-2 4 0" },
  ],
  add_streetlight: [
    { kind: "line", x1: 12, y1: 21, x2: 12, y2: 9 },
    { kind: "circle", cx: 12, cy: 6, r: 2.6 },
    { kind: "line", x1: 7.5, y1: 4.5, x2: 6, y2: 3.2 },
    { kind: "line", x1: 16.5, y1: 4.5, x2: 18, y2: 3.2 },
    { kind: "line", x1: 12, y1: 1.5, x2: 12, y2: 0.2 },
  ],
  add_bench: [
    { kind: "line", x1: 4, y1: 12, x2: 20, y2: 12 },
    { kind: "line", x1: 4, y1: 15.5, x2: 20, y2: 15.5 },
    { kind: "line", x1: 6, y1: 15.5, x2: 6, y2: 20 },
    { kind: "line", x1: 18, y1: 15.5, x2: 18, y2: 20 },
    { kind: "line", x1: 4, y1: 12, x2: 4, y2: 6 },
  ],
  add_pergola: [
    { kind: "rect", x: 4, y: 5, w: 16, h: 4 },
    { kind: "line", x1: 6, y1: 9, x2: 6, y2: 20 },
    { kind: "line", x1: 18, y1: 9, x2: 18, y2: 20 },
    { kind: "line", x1: 9, y1: 5, x2: 9, y2: 9 },
    { kind: "line", x1: 15, y1: 5, x2: 15, y2: 9 },
  ],
  add_kiosk: [
    { kind: "path", d: "M4 10l8-6 8 6" },
    { kind: "rect", x: 5.5, y: 10, w: 13, h: 9 },
    { kind: "line", x1: 9, y1: 19, x2: 9, y2: 14 },
    { kind: "line", x1: 15, y1: 19, x2: 15, y2: 14 },
  ],
  add_playground: [
    { kind: "line", x1: 5, y1: 4, x2: 5, y2: 20 },
    { kind: "line", x1: 19, y1: 4, x2: 19, y2: 20 },
    { kind: "line", x1: 5, y1: 4, x2: 19, y2: 4 },
    { kind: "path", d: "M9 4c0 5 6 5 6 10" },
    { kind: "line", x1: 15, y1: 14, x2: 15, y2: 20 },
  ],
  add_fitness_area: [
    { kind: "line", x1: 2.5, y1: 12, x2: 21.5, y2: 12 },
    { kind: "rect", x: 1.5, y: 9, w: 3, h: 6, rx: 1 },
    { kind: "rect", x: 19.5, y: 9, w: 3, h: 6, rx: 1 },
  ],
  // Three trees along a dashed line.
  plant_tree_row: [
    { kind: "line", x1: 4.5, y1: 19, x2: 4.5, y2: 13 },
    { kind: "circle", cx: 4.5, cy: 9.5, r: 3.2 },
    { kind: "line", x1: 12, y1: 19, x2: 12, y2: 13 },
    { kind: "circle", cx: 12, cy: 9.5, r: 3.2 },
    { kind: "line", x1: 19.5, y1: 19, x2: 19.5, y2: 13 },
    { kind: "circle", cx: 19.5, cy: 9.5, r: 3.2 },
    { kind: "line", x1: 2, y1: 22, x2: 22, y2: 22, dash: [2.2, 2.2] },
  ],
  // Two lamps along a dashed path.
  add_streetlight_path: [
    { kind: "line", x1: 6, y1: 19, x2: 6, y2: 8 },
    { kind: "circle", cx: 6, cy: 5.5, r: 2.3 },
    { kind: "line", x1: 18, y1: 19, x2: 18, y2: 8 },
    { kind: "circle", cx: 18, cy: 5.5, r: 2.3 },
    { kind: "line", x1: 2, y1: 22, x2: 22, y2: 22, dash: [2.2, 2.2] },
  ],
};
