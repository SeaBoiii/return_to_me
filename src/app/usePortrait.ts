import { useEffect, useState } from 'react';

/** Whether a media query matches, kept up to date as the screen turns or resizes. */
export function useMedia(media: string) {
  const [matches, setMatches] = useState(() => window.matchMedia(media).matches);
  useEffect(() => {
    const query = window.matchMedia(media);
    const update = () => setMatches(query.matches);
    query.addEventListener('change', update);
    return () => query.removeEventListener('change', update);
  }, [media]);
  return matches;
}

export const usePortrait = () => useMedia('(orientation: portrait)');
