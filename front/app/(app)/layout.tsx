import { Sidebar } from '@/components/sidebar';
import { Topbar } from '@/components/topbar';

export default function AppLayout({ children }: { children: React.ReactNode }) {
  return (
    <div className="flex min-h-screen bg-surface-sunken">
      <Sidebar />
      <div className="flex-1 overflow-auto flex flex-col">
        <Topbar />
        <div className="p-5 flex-1">{children}</div>
      </div>
    </div>
  );
}
