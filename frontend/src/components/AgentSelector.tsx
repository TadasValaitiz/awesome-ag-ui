import type { AgentType } from '../App'
import { MessageSquare, Search, ListTodo } from 'lucide-react'
import { cn } from '../lib/utils'

interface AgentSelectorProps {
  currentAgent: AgentType
  onAgentChange: (agent: AgentType) => void
}

export function AgentSelector({ currentAgent, onAgentChange }: AgentSelectorProps) {
  const agents: { type: AgentType; icon: React.ReactNode; label: string; description: string }[] = [
    {
      type: 'chat',
      icon: <MessageSquare className="h-5 w-5" />,
      label: 'Chat Agent',
      description: 'General conversation and Q&A'
    },
    {
      type: 'research',
      icon: <Search className="h-5 w-5" />,
      label: 'Research Agent',
      description: 'Web search and analysis'
    },
    {
      type: 'task',
      icon: <ListTodo className="h-5 w-5" />,
      label: 'Task Agent',
      description: 'Planning and execution'
    },
  ]

  return (
    <div className="space-y-2">
      <h3 className="text-sm font-semibold text-muted-foreground mb-3">Select Agent</h3>
      <div className="grid gap-2">
        {agents.map(({ type, icon, label, description }) => (
          <button
            key={type}
            onClick={() => onAgentChange(type)}
            className={cn(
              "flex items-start gap-3 p-3 rounded-lg text-left transition-all border",
              currentAgent === type
                ? "bg-primary text-primary-foreground border-primary shadow-md"
                : "bg-card hover:bg-accent border-border"
            )}
          >
            <div className={cn(
              "mt-0.5",
              currentAgent === type ? "text-primary-foreground" : "text-muted-foreground"
            )}>
              {icon}
            </div>
            <div className="flex-1">
              <div className="font-medium text-sm">{label}</div>
              <div className={cn(
                "text-xs mt-0.5",
                currentAgent === type ? "text-primary-foreground/80" : "text-muted-foreground"
              )}>
                {description}
              </div>
            </div>
          </button>
        ))}
      </div>
    </div>
  )
}
