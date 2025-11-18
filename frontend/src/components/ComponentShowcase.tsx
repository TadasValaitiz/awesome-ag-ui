import { Bot, Zap, MessageCircle, Activity } from 'lucide-react'

export function ComponentShowcase() {
  const features = [
    {
      icon: <Bot className="h-6 w-6" />,
      title: "Multiple Agents",
      description: "Three specialized LangGraph agents: Chat, Research, and Task planning",
    },
    {
      icon: <Zap className="h-6 w-6" />,
      title: "Real-time Streaming",
      description: "Server-sent events for live agent responses and state updates",
    },
    {
      icon: <MessageCircle className="h-6 w-6" />,
      title: "AG-UI Protocol",
      description: "Standardized agent-to-frontend communication protocol",
    },
    {
      icon: <Activity className="h-6 w-6" />,
      title: "LangGraph Backend",
      description: "Powerful agent orchestration with tool execution",
    },
  ]

  return (
    <div className="space-y-6">
      <h2 className="text-2xl font-bold">Features</h2>
      <div className="grid gap-6 md:grid-cols-2">
        {features.map((feature, index) => (
          <div
            key={index}
            className="bg-card border rounded-lg p-6 space-y-3 hover:border-primary transition-colors"
          >
            <div className="flex items-center gap-3">
              <div className="p-2 bg-primary/10 text-primary rounded-md">
                {feature.icon}
              </div>
              <h3 className="font-semibold text-lg">{feature.title}</h3>
            </div>
            <p className="text-sm text-muted-foreground leading-relaxed">
              {feature.description}
            </p>
          </div>
        ))}
      </div>

      <div className="mt-8 space-y-4">
        <h2 className="text-2xl font-bold">About AG-UI</h2>
        <div className="bg-card border rounded-lg p-6 space-y-4">
          <p className="text-muted-foreground leading-relaxed">
            AG-UI (Agent-User Interaction) is an open-source protocol that standardizes
            communication between AI agents and user-facing applications. It enables
            real-time streaming, state synchronization, and seamless integration.
          </p>
          <div className="flex flex-wrap gap-2">
            <span className="px-3 py-1 bg-primary/10 text-primary rounded-full text-sm font-medium">
              LangGraph
            </span>
            <span className="px-3 py-1 bg-primary/10 text-primary rounded-full text-sm font-medium">
              FastAPI
            </span>
            <span className="px-3 py-1 bg-primary/10 text-primary rounded-full text-sm font-medium">
              React
            </span>
            <span className="px-3 py-1 bg-primary/10 text-primary rounded-full text-sm font-medium">
              OpenAI
            </span>
            <span className="px-3 py-1 bg-primary/10 text-primary rounded-full text-sm font-medium">
              TypeScript
            </span>
          </div>
        </div>
      </div>

      <div className="mt-8 space-y-4">
        <h2 className="text-2xl font-bold">Try the Agents</h2>
        <div className="bg-card border rounded-lg p-6 space-y-4">
          <div className="space-y-3">
            <div className="flex items-start gap-3">
              <div className="mt-0.5 h-2 w-2 rounded-full bg-green-500" />
              <div>
                <h4 className="font-semibold">Chat Agent</h4>
                <p className="text-sm text-muted-foreground">
                  Try: "Tell me a joke" or "Explain quantum computing"
                </p>
              </div>
            </div>
            <div className="flex items-start gap-3">
              <div className="mt-0.5 h-2 w-2 rounded-full bg-blue-500" />
              <div>
                <h4 className="font-semibold">Research Agent</h4>
                <p className="text-sm text-muted-foreground">
                  Try: "Research the latest AI trends" or "Analyze this data..."
                </p>
              </div>
            </div>
            <div className="flex items-start gap-3">
              <div className="mt-0.5 h-2 w-2 rounded-full bg-purple-500" />
              <div>
                <h4 className="font-semibold">Task Agent</h4>
                <p className="text-sm text-muted-foreground">
                  Try: "Create a plan to build a web app" or "Break down this project..."
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
