import type { AgentType } from '../App'
import { CopilotChat } from "@copilotkit/react-ui"
import { AgentSelector } from '../components/AgentSelector'
import { ComponentShowcase } from '../components/ComponentShowcase'

interface SplitLayoutProps {
  agent: AgentType
  onAgentChange: (agent: AgentType) => void
}

export function SplitLayout({ agent, onAgentChange }: SplitLayoutProps) {
  return (
    <div className="h-full w-full grid grid-cols-1 lg:grid-cols-2">
      {/* Left panel - Content */}
      <div className="h-full overflow-auto border-r bg-background">
        <div className="max-w-3xl mx-auto p-6 space-y-8">
          <div className="space-y-4">
            <h1 className="text-4xl font-bold tracking-tight">
              Split View Layout
            </h1>
            <p className="text-lg text-muted-foreground">
              Chat with agents while viewing content side by side.
            </p>
          </div>

          <div className="bg-card border rounded-lg p-6">
            <AgentSelector currentAgent={agent} onAgentChange={onAgentChange} />
          </div>

          <ComponentShowcase />
        </div>
      </div>

      {/* Right panel - Chat */}
      <div className="h-full overflow-hidden bg-card">
        <CopilotChat
          className="h-full"
          labels={{
            title: `${agent.charAt(0).toUpperCase() + agent.slice(1)} Agent`,
            initial: `Hello! I'm your ${agent} agent. How can I help you today?`,
          }}
        />
      </div>
    </div>
  )
}
