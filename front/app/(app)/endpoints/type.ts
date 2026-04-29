export interface TestResult {
  data: unknown | null;
  error: string | null;
}

export interface EndpointDef {
  key: string;
  method: string;
  path: string;
  description: string;
}
