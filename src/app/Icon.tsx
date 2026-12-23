import type { ReactNode } from 'react';

const paths = {
  menu: <path d="M4 7h16M4 12h16M4 17h10" />,
  expand: <path d="M9 4H4v5M15 4h5v5M20 15v5h-5M4 15v5h5" />,
  back: <path d="M9 7 4 12l5 5M4 12h11a5 5 0 0 1 5 5v1" />,
  history: <path d="M4 12a8 8 0 1 0 2.6-5.9M4 4v4h4M12 8v4.5l3 1.8" />,
  play: <path d="M8 5.5v13l10.5-6.5z" />,
  pause: <path d="M9 6v12M15 6v12" />,
  auto: <path d="M5 7l6 5-6 5zM13 7l6 5-6 5z" />,
  replay: <path d="M20 12a8 8 0 1 1-2.6-5.9M20 4v4h-4" />,
  next: <path d="M5 12h14M13 6l6 6-6 6" />,
  close: <path d="M6 6l12 12M18 6 6 18" />,
  lock: <path d="M7 11V8a5 5 0 0 1 10 0v3M6 11h12v9H6z" />,
  check: <path d="M5 12.5l4.5 4.5L19 7.5" />,
  chapters: <path d="M12 6c-2-1.6-4.6-2-8-1.8v13.6c3.4-.2 6 .2 8 1.8 2-1.6 4.6-2 8-1.8V4.2c-3.4-.2-6 .2-8 1.8zM12 6v13.5" />,
  settings: <path d="M4 7h9M17 7h3M4 17h3M11 17h9M15 4.500v5M9 14.500v5" />,
  offline: <path d="M12 4v11M7.500 10.500 12 15l4.500-4.500M5 20h14" />,
  credits: <path d="M12 20s-7.500-4.400-7.500-10A4.200 4.200 0 0 1 12 7.500 4.200 4.200 0 0 1 19.500 10c0 5.600-7.500 10-7.500 10z" />,
  skip: <path d="M5 6l7 6-7 6zM13 6l6 6-6 6M20 6v12" />,
  help: <path d="M9 9a3 3 0 1 1 4.200 2.700c-.8.400-1.200 1-1.200 1.900v.4M12 17.500v.1" />,
  note: <path d="M6 4h9l4 4v12H6zM14 4v5h5M9 13h7M9 16.500h5" />,
  home: <path d="M4 11.500 12 5l8 6.500M6.500 10v9h11v-9" />,
} satisfies Record<string, ReactNode>;

export type IconName = keyof typeof paths;

/** One line weight and one grid for every control. Always decorative: the button carries the name. */
export function Icon({ name, size = 22 }: { readonly name: IconName; readonly size?: number }) {
  return <svg aria-hidden="true" focusable="false" width={size} height={size} viewBox="0 0 24 24" fill={name === 'play' ? 'currentColor' : 'none'}
    stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round">{paths[name]}</svg>;
}
