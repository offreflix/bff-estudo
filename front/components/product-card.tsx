import type { Product } from '@/lib/types';

function stockStyle(stock: number) {
  if (stock === 0) return 'bg-[#FCEBEB] text-[#A32D2D]';
  if (stock <= 3) return 'bg-[#FAEEDA] text-[#854F0B]';
  return 'bg-[#EAF3DE] text-[#3B6D11]';
}

function stockLabel(stock: number) {
  if (stock === 0) return 'esgotado';
  if (stock <= 3) return `últimas ${stock}`;
  return `${stock} un.`;
}

export function ProductCard({ product }: { product: Product }) {
  return (
    <div className="bg-surface border border-edge-faint rounded-[10px] p-[13px] transition-colors duration-[120ms] hover:border-edge-soft">
      <div className="text-[10px] uppercase tracking-[0.5px] text-content-dim mb-[5px]">
        {product.category || 'sem categoria'}
      </div>
      <div className="text-[13px] font-medium text-content mb-[7px] leading-[1.3]">
        {product.name}
      </div>
      <div className="text-[15px] font-medium text-accent-dark">{product.price_formatted}</div>
      <div className="flex justify-between items-center mt-2">
        <span className={`text-[11px] px-1.5 py-0.5 rounded ${stockStyle(product.stock)}`}>
          {stockLabel(product.stock)}
        </span>
      </div>
    </div>
  );
}
