import * as THREE from "three";
import { elementYaw, instanced, toLocal, type PartBuilder } from "civic-engagement";
import {
  buildBenchGeometry,
  buildDrinkingFountainGeometry,
  buildFitnessGeometry,
  buildFountainGeometry,
  buildKioskGeometry,
  buildPergolaFoliageGeometry,
  buildPergolaGeometry,
  buildPlaygroundGeometry,
  buildShrubGeometry,
  buildSplashPavingGeometry,
  buildSplashWaterGeometry,
  buildTrafficSignalGeometry,
} from "./furniture";
import {
  fitnessEquipment,
  foliage,
  fountainIron,
  fountainStone,
  furniture,
  kioskBody,
  naturalPlayEquipment,
  pergolaMetal,
  pergolaTimber,
  playgroundEquipment,
  trafficSignalMetal,
  waterFeature,
} from "./materials";

/** A ground-level fountain's radius by its size: the model's
 * (bologna_civic_dt/parameters.py SPLASH_FOUNTAIN_RADIUS_M). */
const SPLASH_RADIUS_M: Record<string, number> = { small: 2.0, medium: 3.0, large: 4.5 };

/** Instances batched by a key (a size, a kind): each key its own geometry. */
function batches() {
  const map = new Map<string, THREE.Matrix4[]>();
  return {
    map,
    add(key: string, matrix: THREE.Matrix4) {
      const batch = map.get(key) ?? [];
      batch.push(matrix);
      map.set(key, batch);
    },
  };
}

/** Street furniture, one instanced mesh per kind. Streetlights are a part
 * of their own (streetlights.ts): each needs an individual light, not just
 * instanced geometry. */
export const buildFurniture: PartBuilder = ({ elements, anchor, materials, terrain }) => {
  const group = new THREE.Group();
  group.name = "furniture";

  const benches: THREE.Matrix4[] = [];
  const fountains: THREE.Matrix4[] = [];
  const kiosks: THREE.Matrix4[] = [];
  const playgrounds = batches(); // by style
  const shrubs: THREE.Matrix4[] = [];
  const drinkingFountains: THREE.Matrix4[] = [];
  const splashFountains = batches(); // by size
  const fitnessAreas: THREE.Matrix4[] = [];
  const trafficSignals: THREE.Matrix4[] = [];
  // Pergola geometry depends on the card's `size` param, its material on
  // `material`, its climbing plants on `green`: batched by all three.
  const pergolas = batches();

  for (const element of elements) {
    if (element.geometry.type !== "Point") continue;
    const [lng, lat] = element.geometry.coordinates;
    const [x, z] = toLocal(anchor, lng, lat);
    const y = terrain.heightAt(x, z);

    if (element.type === "bench") {
      const yaw = elementYaw(element.id);
      benches.push(new THREE.Matrix4().makeRotationY(yaw).setPosition(x, y, z));
    } else if (element.type === "water_feature") {
      fountains.push(new THREE.Matrix4().setPosition(x, y, z));
    } else if (element.type === "kiosk") {
      const yaw = elementYaw(element.id);
      kiosks.push(new THREE.Matrix4().makeRotationY(yaw).setPosition(x, y, z));
    } else if (element.type === "playground") {
      const yaw = elementYaw(element.id);
      const style = element.properties.style === "natural" ? "natural" : "plastic";
      playgrounds.add(style, new THREE.Matrix4().makeRotationY(yaw).setPosition(x, y, z));
    } else if (element.type === "shrub") {
      const width = Number(element.properties.diameter ?? 1.8);
      const height = Number(element.properties.height ?? 2.0);
      const yaw = elementYaw(element.id);
      shrubs.push(
        new THREE.Matrix4().compose(
          new THREE.Vector3(x, y, z),
          new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), yaw),
          new THREE.Vector3(width, height, width)
        )
      );
    } else if (element.type === "drinking_fountain") {
      const yaw = elementYaw(element.id);
      drinkingFountains.push(new THREE.Matrix4().makeRotationY(yaw).setPosition(x, y, z));
    } else if (element.type === "splash_fountain") {
      const size = String(element.properties.size ?? "medium");
      splashFountains.add(size in SPLASH_RADIUS_M ? size : "medium", new THREE.Matrix4().setPosition(x, y, z));
    } else if (element.type === "fitness_area") {
      const yaw = elementYaw(element.id);
      fitnessAreas.push(new THREE.Matrix4().makeRotationY(yaw).setPosition(x, y, z));
    } else if (element.type === "pergola") {
      const size = String(element.properties.size ?? "medium");
      const material = element.properties.material === "metal" ? "metal" : "wood";
      const green = element.properties.green === true ? "green" : "bare";
      const yaw = elementYaw(element.id);
      pergolas.add(`${size}|${material}|${green}`, new THREE.Matrix4().makeRotationY(yaw).setPosition(x, y, z));
    } else if (element.type === "traffic_signal") {
      trafficSignals.push(new THREE.Matrix4().setPosition(x, y, z));
    }
  }

  const meshes = [
    instanced(buildBenchGeometry(), furniture(materials), benches, "benches"),
    instanced(buildFountainGeometry(), waterFeature(materials), fountains, "water-features"),
    instanced(buildKioskGeometry(), kioskBody(materials), kiosks, "kiosks"),
    ...[...playgrounds.map].map(([style, transforms]) =>
      instanced(
        buildPlaygroundGeometry(),
        style === "natural" ? naturalPlayEquipment(materials) : playgroundEquipment(materials),
        transforms,
        `playgrounds-${style}`
      )
    ),
    instanced(buildFitnessGeometry(), fitnessEquipment(materials), fitnessAreas, "fitness-areas"),
    instanced(buildShrubGeometry(), foliage(materials), shrubs, "shrubs"),
    instanced(buildDrinkingFountainGeometry(), fountainIron(materials), drinkingFountains, "drinking-fountains"),
    ...[...splashFountains.map].flatMap(([size, transforms]) => [
      instanced(buildSplashPavingGeometry(SPLASH_RADIUS_M[size]), fountainStone(materials), transforms, `splash-paving-${size}`),
      instanced(buildSplashWaterGeometry(SPLASH_RADIUS_M[size]), waterFeature(materials), transforms, `splash-water-${size}`),
    ]),
    ...[...pergolas.map].flatMap(([key, transforms]) => {
      const [size, material, green] = key.split("|");
      const frame = material === "metal" ? pergolaMetal(materials) : pergolaTimber(materials);
      return [
        instanced(buildPergolaGeometry(size), frame, transforms, `pergolas-${key}`),
        green === "green" ? instanced(buildPergolaFoliageGeometry(size), foliage(materials), transforms, `pergola-plants-${key}`) : null,
      ];
    }),
    instanced(buildTrafficSignalGeometry(), trafficSignalMetal(materials), trafficSignals, "traffic-signals"),
  ];
  for (const mesh of meshes) if (mesh) group.add(mesh);
  return { object: group };
};
