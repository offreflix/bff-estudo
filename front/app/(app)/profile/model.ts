import { useState, useEffect } from 'react';
import { useQuery } from '@tanstack/react-query';
import { toast } from 'sonner';
import api from '@/lib/axios';
import { userProfileSchema } from './schema';
import type { UserProfile } from './type';

export function useProfileModel() {
  const [userId, setUserId] = useState(1);

  const query = useQuery<UserProfile>({
    queryKey: ['profile', userId],
    queryFn: async () => {
      const res = await api.get(`/profile/${userId}`);
      return userProfileSchema.parse(res.data);
    },
  });

  useEffect(() => {
    if (query.isError) {
      toast.error(
        `Erro ao buscar /profile/${userId}: ${(query.error as Error).message}`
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
