interface MetricCardProps {
  label: string;
  value: React.ReactNode;
}

export function MetricCard({ label, value }: MetricCardProps) {
  return (
    <div className="bg-surface-raised rounded-[6px] p-[14px]">
      <div className="text-[11px] text-content-muted mb-[5px]">{label}</div>
      <div className="text-[22px] font-medium text-content">{value}</div>
    </div>
  );
}
