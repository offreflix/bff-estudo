'use client';
import { usePathname } from 'next/navigation';

const PAGE_TITLES: Record<string, string> = {
  '/dashboard': 'Dashboard',
  '/catalog': 'Catálogo',
  '/profile': 'Perfil',
  '/endpoints': 'Endpoints',
};

export function Topbar() {
  const pathname = usePathname();
  const title = PAGE_TITLES[pathname] ?? 'BFF Web';

  return (
    <div className="bg-surface border-b border-edge-faint px-[22px] h-[50px] flex items-center justify-between sticky top-0 z-10">
      <span className="text-[14px] font-medium text-content">{title}</span>
      <span className="text-[11px] text-content-dim font-mono">http://localhost:8083</span>
    </div>
  );
}
