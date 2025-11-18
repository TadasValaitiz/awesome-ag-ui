import type { LayoutType } from '../App'
import { Layout, Sidebar, Split } from 'lucide-react'
import { cn } from '../lib/utils'

interface LayoutSelectorProps {
  currentLayout: LayoutType
  onLayoutChange: (layout: LayoutType) => void
}

export function LayoutSelector({ currentLayout, onLayoutChange }: LayoutSelectorProps) {
  const layouts: { type: LayoutType; icon: React.ReactNode; label: string }[] = [
    { type: 'fullpage', icon: <Layout className="h-4 w-4" />, label: 'Full Page' },
    { type: 'sidebar', icon: <Sidebar className="h-4 w-4" />, label: 'Sidebar' },
    { type: 'split', icon: <Split className="h-4 w-4" />, label: 'Split' },
  ]

  return (
    <div className="absolute top-4 right-4 z-50 flex gap-2 bg-card border rounded-lg p-1 shadow-lg">
      {layouts.map(({ type, icon, label }) => (
        <button
          key={type}
          onClick={() => onLayoutChange(type)}
          className={cn(
            "flex items-center gap-2 px-3 py-2 rounded-md text-sm font-medium transition-colors",
            currentLayout === type
              ? "bg-primary text-primary-foreground"
              : "hover:bg-accent hover:text-accent-foreground"
          )}
          title={label}
        >
          {icon}
          <span className="hidden sm:inline">{label}</span>
        </button>
      ))}
    </div>
  )
}
