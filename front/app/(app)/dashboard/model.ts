import { useState, useEffect } from 'react';
import { useQuery } from '@tanstack/react-query';
import { toast } from 'sonner';
import api from '@/lib/axios';
import { dashboardSchema } from './schema';
import type { DashboardData } from './type';

export function useDashboardModel() {
  const [userId, setUserId] = useState(1);

  const query = useQuery<DashboardData>({
    queryKey: ['dashboard', userId],
    queryFn: async () => {
      const res = await api.get(`/dashboard/${userId}`);
      return dashboardSchema.parse(res.data);
    },
  });

  useEffect(() => {
    if (query.isError) {
      toast.error(
        `Erro ao buscar /dashboard/${userId}: ${(query.error as Error).message}`
      );
    }
  }, [query.isError, query.error, userId]);

  return {
    data: query.data,
    isPending: query.isPending,
    isError: query.isError,
    userId,
    setUserId,
  };
}
