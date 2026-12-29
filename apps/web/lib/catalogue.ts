export type CatalogueConcept = {
  id: number;
  slug: string;
  name: string;
  type: string;
  language: string;
  tone: string;
  mark: string;
  description: string;
  synopsis: string;
  year: string;
  duration: string;
  availableAudio: string[];
};

export const catalogueConcepts: CatalogueConcept[] = [
  { id: 1, slug: "beyond-the-monsoon", name: "Beyond the Monsoon", type: "Drama", language: "Hindi", tone: "rose", mark: "雨", description: "A family drama concept set across changing seasons.", synopsis: "Across generations, a family finds that the stories they carry can cross every distance. This fictional title is a design concept for the future JANGMI catalogue.", year: "Concept", duration: "Feature concept", availableAudio: ["Hindi", "English", "Bengali", "Tamil", "Telugu"] },
  { id: 2, slug: "neon-seoul", name: "Neon Seoul", type: "K-drama", language: "Korean", tone: "violet", mark: "서울", description: "A city romance concept under neon skies.", synopsis: "Two strangers follow separate paths through a city that never sleeps, until their worlds begin to overlap. This fictional title is a design concept for the future JANGMI catalogue.", year: "Concept", duration: "Series concept", availableAudio: ["Korean", "Hindi", "English", "Tamil"] },
  { id: 3, slug: "the-last-orbit", name: "The Last Orbit", type: "Sci-fi", language: "English", tone: "blue", mark: "◎", description: "A science-fiction concept at the edge of space.", synopsis: "On the edge of an unexplored frontier, a small crew faces the biggest question of their lives. This fictional title is a design concept for the future JANGMI catalogue.", year: "Concept", duration: "Feature concept", availableAudio: ["English", "Hindi", "Bengali", "Telugu"] },
  { id: 4, slug: "paper-kingdom", name: "Paper Kingdom", type: "Animation", language: "Japanese", tone: "gold", mark: "紙", description: "An animated adventure concept drawn from imagination.", synopsis: "A curious young explorer discovers a world that changes with every page. This fictional title is a design concept for the future JANGMI catalogue.", year: "Concept", duration: "Feature concept", availableAudio: ["Japanese", "Hindi", "English", "Malayalam"] },
  { id: 5, slug: "river-of-stars", name: "River of Stars", type: "Documentary", language: "Bengali", tone: "teal", mark: "✳", description: "A nature documentary concept about life along a river.", synopsis: "A journey through the landscapes, communities and wildlife connected by one remarkable river. This fictional title is a design concept for the future JANGMI catalogue.", year: "Concept", duration: "Documentary concept", availableAudio: ["Bengali", "Hindi", "English", "Assamese"] },
  { id: 6, slug: "little-big-worlds", name: "Little Big Worlds", type: "Animation", language: "Hindi", tone: "pink", mark: "世", description: "A family animation concept for all ages.", synopsis: "Small discoveries lead to enormous adventures in a world where curiosity is the greatest superpower. This fictional title is a design concept for the future JANGMI catalogue.", year: "Concept", duration: "Series concept", availableAudio: ["Hindi", "English", "Tamil", "Kannada"] },
];

export function getCatalogueConcept(slug: string) {
  return catalogueConcepts.find((title) => title.slug === slug);
}
