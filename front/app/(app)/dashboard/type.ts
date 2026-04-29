import type { Product } from '@/lib/types';

export type { Product };

export interface UserProfile {
  id: number;
  name: string;
  preferences: string[];
  avatar: string | null;
}

export interface DashboardData {
  user: UserProfile;
  featured_products: Product[];
  errors: string[];
}
