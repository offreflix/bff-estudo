'use client';

interface UidSelectorProps {
  userId: number;
  onSelect: (id: number) => void;
  ids?: number[];
}

export function UidSelector({ userId, onSelect, ids = [1, 2, 3, 4, 5] }: UidSelectorProps) {
  return (
    <div className="flex items-center gap-1.5 mb-4 flex-wrap">
      <span className="text-[13px] text-content-muted">user_id:</span>
      {ids.map((id) => (
        <button
          key={id}
          type="button"
          onClick={() => onSelect(id)}
          className={[
            'px-[11px] py-1 rounded-full border text-[12px] cursor-pointer transition-all duration-[120ms]',
            userId === id
              ? 'bg-accent-light text-accent-dark border-accent'
              : 'border-edge-soft bg-transparent text-content-muted hover:bg-surface-raised hover:text-content',
          ].join(' ')}
        >
          {id}
        </button>
      ))}
    </div>
  );
}
