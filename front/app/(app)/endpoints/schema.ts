import { z } from 'zod';

export const dashTestSchema = z.object({
  user_id: z.number().int().min(1),
});

export const searchTestSchema = z.object({
  query: z.string().min(1),
});

export const profileTestSchema = z.object({
  user_id: z.number().int().min(1),
});

export type DashTestForm = z.infer<typeof dashTestSchema>;
export type SearchTestForm = z.infer<typeof searchTestSchema>;
export type ProfileTestForm = z.infer<typeof profileTestSchema>;
