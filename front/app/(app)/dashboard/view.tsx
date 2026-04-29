'use client';
import { UidSelector } from '@/components/uid-selector';
import { MetricCard } from '@/components/metric-card';
import { FeaturedItem } from '@/components/featured-item';
import { useDashboardModel } from './model';

function Spinner({ userId }: { userId: number }) {
  return (
    <div className="flex items-center gap-2 text-[13px] text-content-dim py-5">
      <div className="w-[14px] h-[14px] border-2 border-edge-faint border-t-accent rounded-full animate-spin shrink-0" />
      buscando /dashboard/{userId}...
    </div>
  );
}

export function DashboardView() {
  const { data, isPending, userId, setUserId } = useDashboardModel();

  return (
    <>
      <UidSelector userId={userId} onSelect={setUserId} />

      {isPending && <Spinner userId={userId} />}

      {data && (
        <>
          <div className="grid grid-cols-[repeat(auto-fit,minmax(120px,1fr))] gap-[10px] mb-5">
            <MetricCard label="em destaque" value={data.featured_products.length} />
            <MetricCard label="preferências" value={data.user.preferences.length} />
            <MetricCard label="erros" value={data.errors.length} />
            <MetricCard
              label="usuário"
              value={
                <span className="text-[15px] mt-1 block">
                  {data.user.name.split(' ')[0]}
                </span>
              }
            />
          </div>

          <div className="flex items-center justify-between mb-3">
            <span className="text-[13px] font-medium text-content">Produtos em destaque</span>
            <span className="text-[11px] px-2 py-0.5 rounded-full bg-accent-light text-accent-dark font-medium">
              {data.featured_products.length} itens
            </span>
          </div>

          <div className="flex flex-col gap-[7px] mb-5">
            {data.featured_products.length === 0 ? (
              <div className="text-center py-7 text-content-dim text-[13px]">
                nenhum produto em destaque
              </div>
            ) : (
              data.featured_products.map((p) => <FeaturedItem key={p.id} product={p} />)
            )}
          </div>

          {data.errors.length > 0 && (
            <>
              <div className="h-px bg-edge-faint my-4" />
              <div className="text-[13px] font-medium text-content mb-2">Erros reportados</div>
              <div className="bg-surface-danger border border-edge-danger rounded-[6px] px-[13px] py-[11px] text-[13px] text-content-danger">
                {data.errors.map((e, i) => (
                  <div key={i}>⚠ {e}</div>
                ))}
              </div>
            </>
          )}
        </>
      )}
    </>
  );
}
