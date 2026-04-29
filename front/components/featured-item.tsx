import type { Product } from '@/lib/types';

export function FeaturedItem({ product }: { product: Product }) {
  return (
    <div className="flex items-center justify-between px-3 py-[9px] bg-surface-raised rounded-[6px] text-[13px]">
      <div>
        <div className="font-medium text-content">{product.name}</div>
        <div className="text-[11px] text-content-dim mt-0.5">{product.category || '—'}</div>
      </div>
      <div className="font-medium text-[14px] text-accent-dark">{product.price_formatted}</div>
    </div>
  );
}
