'use client';
import { UidSelector } from '@/components/uid-selector';
import { useProfileModel } from './model';

function initials(name: string) {
  return (name || '?')
    .split(' ')
    .slice(0, 2)
    .map((n) => n[0])
    .join('')
    .toUpperCase();
}

export function ProfileView() {
  const { data, isPending, userId, setUserId } = useProfileModel();

  return (
    <>
      <UidSelector userId={userId} onSelect={setUserId} />

      {isPending && (
        <div className="flex items-center gap-2 text-[13px] text-content-dim py-5">
          <div className="w-[14px] h-[14px] border-2 border-edge-faint border-t-accent rounded-full animate-spin shrink-0" />
          buscando /profile/{userId}...
        </div>
      )}

      {data && (
        <div className="bg-surface border border-edge-faint rounded-[10px] overflow-hidden max-w-[440px]">
          {/* Header */}
          <div className="bg-surface-raised px-5 py-5 flex items-center gap-[14px] border-b border-edge-faint">
            <div className="w-[50px] h-[50px] rounded-full bg-accent-light text-accent-dark flex items-center justify-center text-[18px] font-medium shrink-0 overflow-hidden">
              {data.avatar ? (
                // eslint-disable-next-line @next/next/no-img-element
                <img src={data.avatar} alt={data.name} className="w-full h-full object-cover" />
              ) : (
                initials(data.name)
              )}
            </div>
            <div>
              <div className="text-[16px] font-medium text-content">{data.name}</div>
              <div className="text-[12px] text-content-dim mt-0.5">ID {data.id}</div>
            </div>
          </div>

          {/* Body */}
          <div className="px-5 py-[18px]">
            <div className="text-[13px] font-medium text-content">Preferências</div>
            <div className="flex flex-wrap gap-[5px] mt-[7px]">
              {data.preferences.length ? (
                data.preferences.map((p) => (
                  <span
                    key={p}
                    className="text-[12px] px-[9px] py-[3px] rounded-full bg-surface-raised text-content-muted border border-edge-faint"
                  >
                    {p}
                  </span>
                ))
              ) : (
                <span className="text-[13px] text-content-dim">sem preferências</span>
              )}
            </div>

            <div className="h-px bg-edge-faint my-4" />

            <div className="text-[13px] font-medium text-content">Avatar</div>
            <div className="text-[13px] text-content-muted break-all mt-1.5">
              {data.avatar ?? 'null'}
            </div>
          </div>
        </div>
      )}
    </>
  );
}
