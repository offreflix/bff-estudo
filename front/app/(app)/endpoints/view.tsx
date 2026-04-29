'use client';
import { useEndpointsModel } from './model';

function MethodBadge({ method }: { method: string }) {
  return (
    <span className="text-[10px] font-medium px-1.5 py-0.5 rounded bg-[#E6F1FB] text-[#185FA5] shrink-0 mt-0.5">
      {method}
    </span>
  );
}

interface TestResultBoxProps {
  result?: { data: unknown | null; error: string | null };
}

function TestResultBox({ result }: TestResultBoxProps) {
  if (!result) return null;
  return (
    <div className="mt-2 bg-surface-raised rounded-[6px] px-3 py-[10px] font-mono text-[11px] text-content-muted whitespace-pre-wrap break-all max-h-[180px] overflow-auto">
      {result.error ? `Erro: ${result.error}` : JSON.stringify(result.data, null, 2)}
    </div>
  );
}

export function EndpointsView() {
  const {
    results,
    loading,
    dashForm,
    searchForm,
    profileForm,
    testDashboard,
    testCatalog,
    testSearch,
    testProfile,
  } = useEndpointsModel();

  const btnClass =
    'px-[10px] py-1 rounded-[6px] border border-edge-soft bg-transparent text-[11px] text-content-muted cursor-pointer transition-all duration-[120ms] hover:bg-surface-raised hover:text-content whitespace-nowrap';

  const inputClass =
    'w-[56px] text-[12px] border border-edge-soft rounded-[4px] px-1.5 py-1 bg-surface text-content outline-none focus:border-accent';

  return (
    <>
      <div className="flex items-center justify-between mb-[14px]">
        <span className="text-[13px] font-medium text-content">Endpoints — teste direto</span>
        <span className="text-[11px] px-2 py-0.5 rounded-full bg-accent-light text-accent-dark font-medium">
          4 rotas
        </span>
      </div>

      <div className="flex flex-col gap-2">
        {/* Dashboard */}
        <div className="bg-surface border border-edge-faint rounded-[10px] px-[14px] py-3 flex flex-col">
          <div className="flex items-start gap-[10px]">
            <MethodBadge method="GET" />
            <div className="flex-1">
              <div className="text-[12.5px] font-medium text-content font-mono">
                /dashboard/{'{user_id}'}
              </div>
              <div className="text-[12px] text-content-muted mt-0.5">Dashboard do usuário</div>
            </div>
            <input
              type="number"
              className={inputClass}
              {...dashForm.register('user_id', { valueAsNumber: true })}
            />
            <button
              type="button"
              className={btnClass}
              onClick={testDashboard}
              disabled={loading['dash']}
            >
              {loading['dash'] ? 'testando...' : 'testar'}
            </button>
          </div>
          <TestResultBox result={results['dash']} />
        </div>

        {/* Catalog */}
        <div className="bg-surface border border-edge-faint rounded-[10px] px-[14px] py-3 flex flex-col">
          <div className="flex items-start gap-[10px]">
            <MethodBadge method="GET" />
            <div className="flex-1">
              <div className="text-[12.5px] font-medium text-content font-mono">/catalog</div>
              <div className="text-[12px] text-content-muted mt-0.5">Lista todos os produtos</div>
            </div>
            <button
              type="button"
              className={btnClass}
              onClick={testCatalog}
              disabled={loading['catalog']}
            >
              {loading['catalog'] ? 'testando...' : 'testar'}
            </button>
          </div>
          <TestResultBox result={results['catalog']} />
        </div>

        {/* Search */}
        <div className="bg-surface border border-edge-faint rounded-[10px] px-[14px] py-3 flex flex-col">
          <div className="flex items-start gap-[10px]">
            <MethodBadge method="GET" />
            <div className="flex-1">
              <div className="text-[12.5px] font-medium text-content font-mono">
                /catalog/search?q={'{query}'}
              </div>
              <div className="text-[12px] text-content-muted mt-0.5">Busca por palavra-chave</div>
            </div>
            <input
              type="text"
              className="w-[90px] text-[12px] border border-edge-soft rounded-[4px] px-1.5 py-1 bg-surface text-content outline-none focus:border-accent"
              {...searchForm.register('query')}
            />
            <button
              type="button"
              className={btnClass}
              onClick={testSearch}
              disabled={loading['search']}
            >
              {loading['search'] ? 'testando...' : 'testar'}
            </button>
          </div>
          <TestResultBox result={results['search']} />
        </div>

        {/* Profile */}
        <div className="bg-surface border border-edge-faint rounded-[10px] px-[14px] py-3 flex flex-col">
          <div className="flex items-start gap-[10px]">
            <MethodBadge method="GET" />
            <div className="flex-1">
              <div className="text-[12.5px] font-medium text-content font-mono">
                /profile/{'{user_id}'}
              </div>
              <div className="text-[12px] text-content-muted mt-0.5">Perfil do usuário</div>
            </div>
            <input
              type="number"
              className={inputClass}
              {...profileForm.register('user_id', { valueAsNumber: true })}
            />
            <button
              type="button"
              className={btnClass}
              onClick={testProfile}
              disabled={loading['profile']}
            >
              {loading['profile'] ? 'testando...' : 'testar'}
            </button>
          </div>
          <TestResultBox result={results['profile']} />
        </div>
      </div>
    </>
  );
}
