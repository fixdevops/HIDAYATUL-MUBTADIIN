import { cn } from '../lib/utils';

export function LogoMark({ className }: { className?: string; iconClassName?: string }) {
    return (
        <img
            src="/logotpq.png"
            alt="Logo TPQ Hidayatul Mubtadiin"
            className={cn('h-10 w-10 shrink-0 object-contain', className)}
        />
    );
}

export function Wordmark({ dark = false, compact = false }: { dark?: boolean; compact?: boolean }) {
    return (
        <span className="leading-tight">
            <span
                className={cn(
                    'block text-[15px] font-semibold tracking-[-0.01em]',
                    dark ? 'text-cream' : 'text-ink',
                )}
            >
                Hidayatul Mubtadiin
            </span>
            {!compact && (
                <span
                    className={cn(
                        'mt-1 block text-[9px] font-semibold uppercase tracking-[0.18em]',
                        dark ? 'text-cream/55' : 'text-ink/50',
                    )}
                >
                    TPQ · Tlogohaji
                </span>
            )}
        </span>
    );
}
