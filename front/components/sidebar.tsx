'use client';
import Link from 'next/link';
import { usePathname } from 'next/navigation';

const NAV_GROUPS = [
  {
    section: 'páginas',
    items: [
      { href: '/dashboard', label: 'Dashboard' },
      { href: '/catalog', label: 'Catálogo' },
      { href: '/profile', label: 'Perfil' },
    ],
  },
  {
    section: 'dev',
    items: [{ href: '/endpoints', label: 'Endpoints' }],
  },
];

export function Sidebar() {
  const pathname = usePathname();

  return (
    <nav className="w-[196px] shrink-0 bg-surface border-r border-edge-faint flex flex-col py-5">
      <div className="px-[18px] pb-4 border-b border-edge-faint mb-2.5">
        <div className="text-[17px] font-medium text-content">BFF Web</div>
        <div className="text-[11px] text-content-dim mt-0.5">localhost:8083</div>
      </div>

      {NAV_GROUPS.map(({ section, items }) => (
        <div key={section}>
          <span className="block text-[10px] text-content-dim px-[18px] pt-3 pb-1 tracking-[0.8px] uppercase">
            {section}
          </span>
          {items.map(({ href, label }) => {
            const active = pathname === href;
            return (
              <Link
                key={href}
                href={href}
                className={[
                  'flex items-center gap-2.5 px-[18px] py-2 text-[13px] border-l-2 transition-all duration-[120ms] no-underline',
                  active
                    ? 'text-accent-dark border-l-accent bg-accent-light font-medium'
                    : 'text-content-muted border-l-transparent hover:text-content hover:bg-surface-raised',
                ].join(' ')}
              >
                <span className="w-1.5 h-1.5 rounded-full bg-current shrink-0" />
                {label}
              </Link>
            );
          })}
        </div>
      ))}
    </nav>
  );
}
