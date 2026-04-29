import { useState, useEffect } from 'react';
import { useQuery } from '@tanstack/react-query';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { toast } from 'sonner';
import api from '@/lib/axios';
import { catalogSchema, searchFormSchema, type SearchForm } from './schema';
import type { Product } from '@/lib/types';

export function useCatalogModel() {
  const [activeCategory, setActiveCategory] = useState<string | null>(null);
  const [debouncedSearch, setDebouncedSearch] = useState('');

  const form = useForm<SearchForm>({
    resolver: zodResolver(searchFormSchema),
    defaultValues: { query: '' },
  });

  const search = form.watch('query');

  useEffect(() => {
    const timer = setTimeout(() => setDebouncedSearch(search), 350);
    return () => clearTimeout(timer);
  }, [search]);

  const catalogQuery = useQuery({
    queryKey: ['catalog'],
    queryFn: async () => {
      const res = await api.get('/catalog');
      return catalogSchema.parse(res.data);
    },
  });

  const searchQuery = useQuery({
    queryKey: ['catalog-search', debouncedSearch],
    queryFn: async () => {
      const res = await api.get(
        `/catalog/search?q=${encodeURIComponent(debouncedSearch)}`
      );
      return catalogSchema.parse(res.data);
    },
    enabled: !!debouncedSearch,
  });

  useEffect(() => {
    if (catalogQuery.isError) {
      toast.error(
        `Erro ao buscar /catalog: ${(catalogQuery.error as Error).message}`
      );
    }
  }, [catalogQuery.isError, catalogQuery.error]);

  useEffect(() => {
    if (searchQuery.isError) {
      toast.error(`Erro ao buscar: ${(searchQuery.error as Error).message}`);
    }
  }, [searchQuery.isError, searchQuery.error]);

  const isSearching = !!debouncedSearch;
  const baseProducts: Product[] = isSearching
    ? (searchQuery.data ?? [])
    : (catalogQuery.data ?? []);

  const displayedProducts = activeCategory
    ? baseProducts.filter((p) => p.category === activeCategory)
    : baseProducts;

  const categories = [
    ...new Set(
      (catalogQuery.data ?? []).map((p) => p.category).filter(Boolean)
    ),
  ];

  const isPending = isSearching ? searchQuery.isPending : catalogQuery.isPending;
  const isLoaded = !!catalogQuery.data;

  return {
    form,
    displayedProducts,
    categories,
    isPending,
    isLoaded,
    isSearching,
    activeCategory,
    setActiveCategory,
  };
}
