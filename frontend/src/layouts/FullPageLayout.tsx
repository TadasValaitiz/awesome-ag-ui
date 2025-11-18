import type { AgentType } from '../App'
import { CopilotChat } from "@copilotkit/react-ui"
import { AgentSelector } from '../components/AgentSelector'

interface FullPageLayoutProps {
  agent: AgentType
  onAgentChange: (agent: AgentType) => void
}

export function FullPageLayout({ agent, onAgentChange }: FullPageLayoutProps) {
  return (
    <div className="h-full w-full flex flex-col">
      <div className="bg-card border-b px-6 py-4">
        <h1 className="text-2xl font-bold">AG-UI Full Page Chat</h1>
        <p className="text-sm text-muted-foreground mt-1">
          Immersive chat experience with {agent} agent
        </p>
      </div>
      <div className="flex-1 overflow-hidden">
        <CopilotChat
          className="h-full"
          labels={{
            title: `${agent.charAt(0).toUpperCase() + agent.slice(1)} Agent`,
            initial: `Hello! I'm your ${agent} agent. How can I help you today?`,
          }}
        />
      </div>
      <div className="absolute top-20 left-4 bg-card border rounded-lg p-4 shadow-lg max-w-xs">
        <AgentSelector currentAgent={agent} onAgentChange={onAgentChange} />
      </div>
    </div>
  )
}
