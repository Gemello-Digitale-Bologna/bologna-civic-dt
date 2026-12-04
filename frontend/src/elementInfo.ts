import type { ElementInfo, Pair } from "civic-engagement";

// The info cards of the current situation's things (R56): what each does
// in the model, if anything beyond its name. Drafts, to be revised with the Bologna team;
// the model's figures are bologna_civic_dt/parameters.py's.

type Props = Record<string, unknown>;
type Fact = { label: Pair; value: Pair | string };

const metres = (value: unknown): string | null =>
  typeof value === "number" && value > 0 ? `${value.toFixed(value < 10 ? 1 : 0).replace(".", ",")} m` : null;

/** The facts whose value is known, in order. */
function facts(...rows: [Pair, Pair | string | null | undefined][]): Fact[] {
  return rows.filter((row): row is [Pair, Pair | string] => row[1] != null).map(([label, value]) => ({ label, value }));
}

// OpenStreetMap's values, as found on the sites.
const BUILDING_USES: Record<string, Pair> = {
  apartments: ["Abitazioni", "Housing"],
  office: ["Uffici", "Offices"],
  public: ["Edificio pubblico", "Public building"],
  government: ["Uffici pubblici", "Government offices"],
  church: ["Chiesa", "Church"],
  train_station: ["Stazione ferroviaria", "Railway station"],
  transportation: ["Trasporti", "Transport"],
  hotel: ["Albergo", "Hotel"],
  hostel: ["Ostello", "Hostel"],
  retail: ["Negozi", "Shops"],
  school: ["Scuola", "School"],
  kiosk: ["Chiosco", "Kiosk"],
  parking: ["Parcheggio", "Car park"],
  service: ["Servizi tecnici", "Service building"],
  roof: ["Tettoia", "Canopy"],
};

const GROUND_MATERIALS: Record<string, Pair> = {
  asphalt: ["Asfalto", "Asphalt"],
  concrete: ["Calcestruzzo", "Concrete"],
  sett: ["Cubetti di pietra", "Stone setts"],
  paving_stones: ["Lastre o masselli", "Paving stones"],
  paving: ["Pavimentazione", "Paving"],
  paved: ["Pavimentazione", "Paving"],
  unhewn_cobblestone: ["Ciottoli", "Cobblestones"],
  fine_gravel: ["Ghiaia fine", "Fine gravel"],
  gravel: ["Ghiaia", "Gravel"],
  wood: ["Legno", "Wood"],
};

const STREET_KINDS: Record<string, Pair> = {
  primary: ["Strada principale", "Main road"],
  secondary: ["Strada di scorrimento", "Secondary road"],
  tertiary: ["Strada di quartiere", "Local distributor road"],
  residential: ["Strada residenziale", "Residential street"],
  unclassified: ["Strada locale", "Local road"],
  service: ["Strada di servizio o accesso", "Service road or access"],
};

const CROSSING_KINDS: Record<string, Pair> = {
  traffic_signals: ["Con semaforo", "With traffic lights"],
  marked: ["Strisce pedonali", "Zebra crossing"],
  zebra: ["Strisce pedonali", "Zebra crossing"],
  uncontrolled: ["Strisce, senza semaforo", "Marked, no traffic lights"],
  unmarked: ["Senza strisce", "Unmarked"],
};

const pick = (table: Record<string, Pair>, value: unknown): Pair | null =>
  typeof value === "string" ? (table[value] ?? null) : null;

export const ELEMENT_INFO: { elements: Record<string, ElementInfo>; covers: Record<string, ElementInfo> } = {
  elements: {
    building: {
      title: ["Edificio", "Building"],
      text: [
        "Un edificio esistente. Fa ombra sullo spazio pubblico, secondo la sua altezza e la posizione del sole.",
        "An existing building. It shades the public space, according to its height and the sun's position.",
      ],
      facts: (p: Props) =>
        facts([["Altezza", "Height"], metres(p.height)], [["Uso", "Use"], pick(BUILDING_USES, p.building_kind)]),
    },
    path: {
      title: ["Percorso pedonale", "Footpath"],
      text: [
        "Un percorso o marciapiede esistente. Al sole la sua superficie si scalda: l'asfalto più della pietra, la pietra più della ghiaia o del legno.",
        "An existing path or pavement. In the sun its surface heats up: asphalt more than stone, stone more than gravel or wood.",
      ],
      facts: (p: Props) =>
        facts([["Larghezza", "Width"], metres(p.width)], [["Materiale", "Material"], pick(GROUND_MATERIALS, p.material)]),
    },
    street: {
      title: ["Strada", "Street"],
      text: [
        "Una strada esistente. L'asfalto al sole è la superficie che si scalda di più.",
        "An existing street. Asphalt in the sun is the surface that heats up most.",
      ],
      facts: (p: Props) =>
        facts(
          [["Tipo", "Kind"], pick(STREET_KINDS, p.highway)],
          [["Larghezza", "Width"], metres(p.width)],
          [["Corsie", "Lanes"], typeof p.lanes === "number" ? String(p.lanes) : null],
          [["Senso unico", "One way"], p.oneway === "yes" ? ["Sì", "Yes"] : null]
        ),
    },
    crossing: {
      title: ["Attraversamento pedonale", "Pedestrian crossing"],
      facts: (p: Props) => facts([["Tipo", "Kind"], pick(CROSSING_KINDS, p.crossing_type)]),
    },
    traffic_signal: {
      title: ["Semaforo", "Traffic light"],
    },
    bench: {
      title: ["Panchina", "Bench"],
    },
    streetlight: {
      title: ["Lampione", "Streetlight"],
    },
    water_feature: {
      title: ["Fontana", "Fountain"],
      text: [
        "Una fontana esistente. Nelle giornate calde rinfresca l'aria intorno: fino a 2 °C in meno al bordo, sempre meno allontanandosi.",
        "An existing fountain. On hot days it cools the air around it: up to 2 °C at its edge, less and less further away.",
      ],
    },
  },
  covers: {
    lawn: {
      title: ["Prato", "Lawn"],
      text: [
        "Un prato esistente. Lascia filtrare la pioggia nel terreno e al sole si scalda molto meno della pavimentazione.",
        "An existing lawn. It lets rain into the soil and heats up far less than paving in the sun.",
      ],
    },
    water: {
      title: ["Specchio d'acqua", "Pond"],
      text: [
        "Lo specchio d'acqua esistente. Nelle giornate calde rinfresca l'aria intorno: fino a 2,5 °C in meno sulla riva, sempre meno allontanandosi.",
        "The existing pond. On hot days it cools the air around it: up to 2.5 °C on its bank, less and less further away.",
      ],
    },
    paving: {
      title: ["Pavimentazione", "Paving"],
      text: [
        "La pavimentazione esistente della piazza. Non lascia filtrare la pioggia e al sole accumula calore, che rilascia nelle ore successive.",
        "The square's existing paving. It doesn't let rain through, and in the sun it stores heat, released over the following hours.",
      ],
    },
  },
};
