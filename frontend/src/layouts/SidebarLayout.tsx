import type { AgentType } from '../App'
import { CopilotSidebar } from "@copilotkit/react-ui"
import { AgentSelector } from '../components/AgentSelector'
import { ComponentShowcase } from '../components/ComponentShowcase'

interface SidebarLayoutProps {
  agent: AgentType
  onAgentChange: (agent: AgentType) => void
}

export function SidebarLayout({ agent, onAgentChange }: SidebarLayoutProps) {
  return (
    <div className="h-full w-full relative">
      <CopilotSidebar
        labels={{
          title: `${agent.charAt(0).toUpperCase() + agent.slice(1)} Agent`,
          initial: `Hello! I'm your ${agent} agent. How can I help you today?`,
        }}
        defaultOpen={true}
        clickOutsideToClose={false}
      >
        <div className="h-full overflow-auto">
          <div className="max-w-7xl mx-auto p-6 space-y-8">
            <div className="space-y-4">
              <h1 className="text-4xl font-bold tracking-tight">
                AG-UI Protocol Demo
              </h1>
              <p className="text-lg text-muted-foreground max-w-3xl">
                This application demonstrates the AG-UI (Agent-User Interaction) protocol
                with multiple LangGraph agents. Use the sidebar to interact with different agents.
              </p>
            </div>

            <div className="bg-card border rounded-lg p-6 max-w-sm">
              <AgentSelector currentAgent={agent} onAgentChange={onAgentChange} />
            </div>

            <ComponentShowcase />
          </div>
        </div>
      </CopilotSidebar>
    </div>
  )
}
