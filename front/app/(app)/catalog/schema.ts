import { z } from 'zod';

export const productSchema = z.object({
  id: z.number(),
  name: z.string(),
  category: z.string().nullable().optional(),
  price: z.number().optional(),
  price_formatted: z.string(),
  stock: z.number(),
});

export const catalogSchema = z.array(productSchema);

export const searchFormSchema = z.object({
  query: z.string(),
});

export type SearchForm = z.infer<typeof searchFormSchema>;
