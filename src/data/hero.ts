export interface HeroSlide {
  id: string;
  tab: string;
  eyebrow: string;
  title: string;
  accent: string; // one word shown in italic green
  text: string;
  image: string;
  imageAlt: string;
  position: string; // CSS object-position
  kind: 'portrait' | 'team';
  cta: { label: string; href: string };
  website?: { label: string; href: string }; // the doctor's own site (opens in a new tab)
}


// Four doctors, on equal footing, then the whole team.
// TODO: add `website` for Dr. Mehta and Dr. Hattenbach once the practice sends their site addresses.
export const heroSlides: HeroSlide[] = [
  {
    id: 'rispoli',
    tab: 'Dr. Rispoli',
    kind: 'portrait',
    eyebrow: 'Leia Rispoli, MD',
    title: 'Compassionate pain relief, without surgery.',
    accent: 'Compassionate',
    text: 'Double board-certified in interventional pain medicine. Advanced, non-surgical treatment for acute and chronic pain.',
    image: '/images/hero/leia.jpg',
    imageAlt: 'Dr. Leia Rispoli smiling in a light blue coat',
    position: '50% 18%',
    cta: { label: 'View profile', href: '/dr-rispoli' },
    website: { label: 'Visit her website', href: 'https://www.leiarispolimd.com' },
  },
  {
    id: 'mehta',
    tab: 'Dr. Mehta',
    kind: 'portrait',
    eyebrow: 'Natasha Mehta, MD',
    title: 'Rehabilitation for the whole person.',
    accent: 'whole',
    text: 'Double board-certified in rehabilitation and brain injury medicine. Care that helps you feel like yourself again.',
    image: '/images/hero/natasha.jpg',
    imageAlt: 'Dr. Natasha Mehta smiling in her white coat',
    position: '50% 20%',
    cta: { label: 'View profile', href: '/dr-mehta' },
  },
  {
    id: 'hattenbach',
    tab: 'Dr. Hattenbach',
    kind: 'portrait',
    eyebrow: 'Jacob Hattenbach, DO',
    title: 'Precise spine and joint care.',
    accent: 'Precise',
    text: 'Fellowship-trained in interventional spine and musculoskeletal medicine. Focused, non-surgical answers for back and joint pain.',
    image: '/images/team/hattenbach-hero.jpg',
    imageAlt: 'Dr. Jacob Hattenbach in navy scrubs',
    position: '50% 20%',
    cta: { label: 'View profile', href: '/dr-hattenbach' },
  },
  {
    id: 'vlachos',
    tab: 'Dr. Vlachos',
    kind: 'portrait',
    eyebrow: 'Katrina Vlachos, MD',
    title: 'Care that helps you move better.',
    accent: 'move',
    text: 'Board-certified in physical medicine and rehabilitation. Thoughtful, patient care to help you hurt less.',
    image: '/images/team/vlachos-hero.jpg',
    imageAlt: 'Dr. Katrina Vlachos smiling in her white coat',
    position: '50% 22%',
    cta: { label: 'View profile', href: '/dr-vlachos' },
  },
  {
    id: 'team',
    tab: 'The team',
    kind: 'team',
    eyebrow: 'Westside Interventional Pain & Physiatry',
    title: 'One caring team, close to home.',
    accent: 'caring',
    text: 'Visit us in Marina Del Rey, Newport Beach or Santa Monica.',
    image: '/images/hero/team.jpg',
    imageAlt: 'The Westside Interventional Pain & Physiatry team seated together outdoors',
    position: '50% 50%',
    cta: { label: 'Meet the team', href: '/meet-the-team' },
  },
];
