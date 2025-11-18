import { useState } from 'react'
import { CopilotKit } from "@copilotkit/react-core"
import "@copilotkit/react-ui/styles.css"
import './index.css'
import { LayoutSelector } from './components/LayoutSelector'
import { FullPageLayout } from './layouts/FullPageLayout'
import { SidebarLayout } from './layouts/SidebarLayout'
import { SplitLayout } from './layouts/SplitLayout'

export type LayoutType = 'fullpage' | 'sidebar' | 'split'
export type AgentType = 'chat' | 'research' | 'task'

function App() {
  const [layout, setLayout] = useState<LayoutType>('sidebar')
  const [agent, setAgent] = useState<AgentType>('chat')

  const renderLayout = () => {
    switch (layout) {
      case 'fullpage':
        return <FullPageLayout agent={agent} onAgentChange={setAgent} />
      case 'sidebar':
        return <SidebarLayout agent={agent} onAgentChange={setAgent} />
      case 'split':
        return <SplitLayout agent={agent} onAgentChange={setAgent} />
      default:
        return <SidebarLayout agent={agent} onAgentChange={setAgent} />
    }
  }

  return (
    <CopilotKit runtimeUrl={`http://localhost:8000/agent/${agent}`}>
      <div className="h-screen w-screen overflow-hidden bg-background">
        <LayoutSelector
          currentLayout={layout}
          onLayoutChange={setLayout}
        />
        {renderLayout()}
      </div>
    </CopilotKit>
  )
}

export default App
