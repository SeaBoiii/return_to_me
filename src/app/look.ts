/**
 * How each part of the story is lit. Presentation only: nothing here changes a
 * line, a voice, a choice or the order of a scene.
 */

/** The accent each chapter lends to the interface, from its own light. */
const chapterAccents: Readonly<Record<string, string>> = {
  prologue: '#ffc08a',
  'chapter-1': '#f7cf73',
  'chapter-2': '#8fd8c2',
  'chapter-3': '#b7d98a',
  'chapter-4': '#f3bd72',
  'chapter-5': '#a6d6a0',
  'chapter-ns': '#cdcb86',
  'chapter-6': '#ffa58f',
  'chapter-7': '#b3bff5',
  'chapter-8': '#ffb99c',
  'chapter-9': '#eed3a2',
  'chapter-10': '#a3dfc4',
  'chapter-11': '#fba9ae',
  epilogue: '#ffc2a6',
};
export const DEFAULT_ACCENT = '#ffc08a';
export const chapterAccent = (chapterId: string | undefined): string =>
  (chapterId && chapterAccents[chapterId]) || DEFAULT_ACCENT;

/** The colour of each speaker's name, taken from what they wear. */
const speakerTones: Readonly<Record<string, string>> = {
  'aleem-p6': '#a9d3ff',
  'aleem-sec': '#bfe0f5',
  'aleem-young-adult': '#cfd593',
  'aleem-adult': '#9fd3cf',
  alya: '#ffd37d',
  hana: '#d3c2ff',
  faris: '#ffc76b',
  'mutual-friend': '#d9cfe0',
  syafiqa: '#8fdcb8',
  'mei-lin': '#f7e08c',
  'jia-wen': '#ff9f8d',
  claire: '#b9c8ff',
  imran: '#9dbdf0',
  nadiah: '#a9c3e6',
  aisyah: '#e8bfd6',
  hakim: '#c9d3a5',
  mariam: '#e6a6b4',
  yusuf: '#c8d6c0',
  nurulain: '#ffb0b8',
  'nurul-mother': '#ecccb0',
  'nurul-father': '#b7cbe8',
};
export const speakerTone = (speakerId: string | null | undefined): string | undefined =>
  speakerId ? speakerTones[speakerId] : undefined;

/** The light in a place, so that a person standing in it seems to be there. */
export type SceneLight = 'day' | 'gold' | 'overcast' | 'lamp' | 'dusk' | 'night';
export type SceneAir = 'dust' | 'rain' | 'lights' | 'leaves';
interface SceneMood { readonly light: SceneLight; readonly air?: SceneAir }

const sceneMoods: Readonly<Record<string, SceneMood>> = {
  'bg-dawn-window': { light: 'lamp', air: 'dust' },
  'bg-primary-classroom': { light: 'gold', air: 'dust' },
  'bg-primary-corridor': { light: 'gold', air: 'leaves' },
  'bg-primary-canteen': { light: 'gold', air: 'dust' },
  'bg-graduation-gate': { light: 'gold', air: 'leaves' },
  'bg-bus-stop': { light: 'overcast' },
  'bg-bedroom-2009-warm': { light: 'lamp', air: 'dust' },
  'bg-bedroom-2009': { light: 'night' },
  'bg-alya-bedroom-2010': { light: 'night', air: 'dust' },
  'bg-boys-classroom': { light: 'day', air: 'dust' },
  'bg-boys-classroom-overcast': { light: 'overcast' },
  'bg-boys-school-corridor': { light: 'day' },
  'bg-language-classroom': { light: 'day', air: 'dust' },
  'bg-language-classroom-late': { light: 'overcast' },
  'bg-language-courtyard': { light: 'day', air: 'leaves' },
  'bg-language-corridor-rain': { light: 'overcast', air: 'rain' },
  'bg-bedroom-pc-day': { light: 'day', air: 'dust' },
  'bg-bedroom-pc-night': { light: 'night' },
  'bg-exam-hall': { light: 'overcast' },
  'bg-results-hall': { light: 'overcast' },
  'bg-dark-bedroom': { light: 'night' },
  'bg-hdb-dining': { light: 'overcast', air: 'dust' },
  'bg-jc-walkway': { light: 'day', air: 'leaves' },
  'bg-jc-classroom': { light: 'day', air: 'dust' },
  'bg-jc-study-area': { light: 'lamp' },
  'bg-bus-interior-morning': { light: 'gold', air: 'dust' },
  'bg-bus-interior-evening': { light: 'night' },
  'bg-a-level-results': { light: 'day', air: 'dust' },
  'bg-zoo-path': { light: 'day', air: 'leaves' },
  'bg-zoo-shelter': { light: 'overcast', air: 'leaves' },
  'bg-ns-camp-gate': { light: 'gold', air: 'dust' },
  'bg-ns-bunk-night': { light: 'night' },
  'bg-raya-living-room-2016': { light: 'gold', air: 'dust' },
  'bg-university-corridor': { light: 'day' },
  'bg-university-lecture-theatre': { light: 'day', air: 'dust' },
  'bg-uni-orientation': { light: 'day', air: 'leaves' },
  'bg-uni-study': { light: 'day', air: 'leaves' },
  'bg-uni-dorm': { light: 'day', air: 'dust' },
  'bg-uni-dropoff': { light: 'dusk', air: 'lights' },
  'bg-adult-bedroom': { light: 'lamp', air: 'dust' },
  'bg-uss-evening': { light: 'dusk', air: 'lights' },
  'bg-office-pantry': { light: 'day', air: 'dust' },
  'bg-city-cafe': { light: 'dusk', air: 'lights' },
  'bg-waterfront-night': { light: 'night', air: 'lights' },
  'bg-airport-departure': { light: 'gold', air: 'dust' },
  'bg-holy-land-arrival': { light: 'gold', air: 'dust' },
  'bg-umrah-common-area': { light: 'day', air: 'dust' },
  'bg-makkah-courtyard': { light: 'gold' },
  'bg-madinah-courtyard': { light: 'gold' },
  'bg-nabawi-interior': { light: 'gold', air: 'dust' },
  'bg-jabal-nur-ascent': { light: 'gold', air: 'dust' },
  'bg-jabal-nur-rest': { light: 'gold', air: 'dust' },
  'bg-jabal-rahmah': { light: 'gold', air: 'dust' },
  'bg-yakiniku-date': { light: 'lamp', air: 'lights' },
  'bg-kazakhstan-stay': { light: 'day', air: 'dust' },
  'bg-parents-restaurant': { light: 'gold', air: 'dust' },
  'bg-kallang-pier-sunset': { light: 'dusk', air: 'lights' },
  'cg-kallang-confession': { light: 'dusk', air: 'lights' },
  'cg-uss-confession': { light: 'dusk', air: 'lights' },
  'cg-faris-wingman': { light: 'day', air: 'leaves' },
  'cg-graduation-promise': { light: 'gold', air: 'leaves' },
  'cg-raya-first-sight': { light: 'gold', air: 'dust' },
  'cg-nabawi-release': { light: 'gold', air: 'dust' },
};
export const hasSceneMood = (id: string): boolean => id in sceneMoods;
export const sceneMood = (id: string): SceneMood => sceneMoods[id] ?? { light: 'day' };
