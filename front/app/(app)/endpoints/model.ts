import { useState } from 'react';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { toast } from 'sonner';
import api from '@/lib/axios';
import {
  dashTestSchema,
  searchTestSchema,
  profileTestSchema,
  type DashTestForm,
  type SearchTestForm,
  type ProfileTestForm,
} from './schema';
import type { TestResult } from './type';

export function useEndpointsModel() {
  const [results, setResults] = useState<Record<string, TestResult>>({});
  const [loading, setLoading] = useState<Record<string, boolean>>({});

  const dashForm = useForm<DashTestForm>({
    resolver: zodResolver(dashTestSchema),
    defaultValues: { user_id: 1 },
  });

  const searchForm = useForm<SearchTestForm>({
    resolver: zodResolver(searchTestSchema),
    defaultValues: { query: 'notebook' },
  });

  const profileForm = useForm<ProfileTestForm>({
    resolver: zodResolver(profileTestSchema),
    defaultValues: { user_id: 1 },
  });

  async function runTest(key: string, path: string) {
    setLoading((prev) => ({ ...prev, [key]: true }));
    try {
      const res = await api.get(path);
      setResults((prev) => ({ ...prev, [key]: { data: res.data, error: null } }));
    } catch (e) {
      const msg = (e as Error).message;
      setResults((prev) => ({ ...prev, [key]: { data: null, error: msg } }));
      toast.error(`Erro ao testar ${path}: ${msg}`);
    } finally {
      setLoading((prev) => ({ ...prev, [key]: false }));
    }
  }

  function testDashboard() {
    const { user_id } = dashForm.getValues();
    runTest('dash', `/dashboard/${user_id}`);
  }

  function testCatalog() {
    runTest('catalog', '/catalog');
  }

  function testSearch() {
    const { query } = searchForm.getValues();
    runTest('search', `/catalog/search?q=${encodeURIComponent(query)}`);
  }

  function testProfile() {
    const { user_id } = profileForm.getValues();
    runTest('profile', `/profile/${user_id}`);
  }

  return {
    results,
    loading,
    dashForm,
    searchForm,
    profileForm,
    testDashboard,
    testCatalog,
    testSearch,
    testProfile,
  };
}
