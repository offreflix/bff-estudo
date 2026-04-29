import { z } from 'zod';

export const productSchema = z.object({
  id: z.number(),
  name: z.string(),
  category: z.string().nullable().optional(),
  price: z.number().optional(),
  price_formatted: z.string(),
  stock: z.number(),
});

export const userProfileSchema = z.object({
  id: z.number(),
  name: z.string(),
  preferences: z.array(z.string()),
  avatar: z.string().nullable(),
});

export const dashboardSchema = z.object({
  user: userProfileSchema,
  featured_products: z.array(productSchema),
  errors: z.array(z.string()),
});
