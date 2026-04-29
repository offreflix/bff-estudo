import { z } from 'zod';

export const userProfileSchema = z.object({
  id: z.number(),
  name: z.string(),
  preferences: z.array(z.string()),
  avatar: z.string().nullable(),
});
