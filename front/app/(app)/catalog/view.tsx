'use client';
import { Search } from 'lucide-react';
import { ProductCard } from '@/components/product-card';
import { useCatalogModel } from './model';

export function CatalogView() {
  const {
    form,
    displayedProducts,
    categories,
    isPending,
    isLoaded,
    isSearching,
    activeCategory,
    setActiveCategory,
  } = useCatalogModel();

  const { register, watch } = form;
  const search = watch('query');

  return (
    <>
      {/* Search */}
      <div className="flex gap-2 mb-[14px]">
        <div className="flex items-center gap-[7px] bg-surface-raised border border-edge-faint rounded-[6px] px-[11px] flex-1 focus-within:border-accent transition-colors duration-[120ms]">
          <Search size={13} className="text-content-dim shrink-0" />
          <input
            {...register('query')}
            type="text"
            placeholder="buscar em /catalog/search?q=..."
            className="border-none bg-transparent py-[9px] text-[13px] text-content outline-none flex-1 placeholder:text-content-dim"
          />
        </div>
      </div>

      {/* Category filters */}
      {isLoaded && (
        <div className="flex gap-[5px] mb-[14px] flex-wrap">
          <button
            type="button"
            onClick={() => setActiveCategory(null)}
            className={[
              'px-[10px] py-1 rounded-full border text-[12px] cursor-pointer transition-all duration-[120ms]',
              activeCategory === null
                ? 'bg-surface-raised text-content border-edge'
                : 'border-edge-soft bg-transparent text-content-muted hover:bg-surface-raised hover:text-content hover:border-edge',
            ].join(' ')}
          >
            todos
          </button>
          {categories.map((cat) => (
            <button
              key={cat}
              type="button"
              onClick={() => setActiveCategory(cat)}
              className={[
                'px-[10px] py-1 rounded-full border text-[12px] cursor-pointer transition-all duration-[120ms]',
                activeCategory === cat
                  ? 'bg-surface-raised text-content border-edge'
                  : 'border-edge-soft bg-transparent text-content-muted hover:bg-surface-raised hover:text-content hover:border-edge',
              ].join(' ')}
            >
              {cat}
            </button>
          ))}
        </div>
      )}

      {/* Loading */}
      {isPending && (
        <div className="flex items-center gap-2 text-[13px] text-content-dim mb-3">
          <div className="w-[14px] h-[14px] border-2 border-edge-faint border-t-accent rounded-full animate-spin shrink-0" />
          {isSearching
            ? `buscando /catalog/search?q=${encodeURIComponent(search)}...`
            : 'buscando /catalog...'}
        </div>
      )}

      {/* Header */}
      <div className="flex items-center justify-between mb-3">
        <span className="text-[13px] font-medium text-content">Produtos</span>
        <span className="text-[11px] px-2 py-0.5 rounded-full bg-accent-light text-accent-dark font-medium">
          {isLoaded ? `${displayedProducts.length} itens` : '—'}
        </span>
      </div>

      {/* Grid */}
      <div className="grid grid-cols-[repeat(auto-fill,minmax(150px,1fr))] gap-[10px]">
        {!isLoaded && !isPending ? (
          <div className="col-span-full text-center py-7 text-content-dim text-[13px]">
            Carregue o catálogo...
          </div>
        ) : displayedProducts.length === 0 && !isPending ? (
          <div className="col-span-full text-center py-7 text-content-dim text-[13px]">
            nenhum produto encontrado
          </div>
        ) : (
          displayedProducts.map((p) => <ProductCard key={p.id} product={p} />)
        )}
      </div>
    </>
  );
}
