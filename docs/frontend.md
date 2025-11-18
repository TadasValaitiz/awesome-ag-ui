# Frontend Guide

## Overview

The frontend is a React application built with TypeScript, Vite, Tailwind CSS, and CopilotKit (AG-UI React SDK).

## Setup

### Prerequisites
- Node.js 18+ or Node.js 20+
- npm or yarn

### Installation

```bash
cd frontend
npm install
```

### Development Server

```bash
npm run dev
```

The app will be available at `http://localhost:5173`

### Build for Production

```bash
npm run build
npm run preview  # Preview production build
```

## Project Structure

```
frontend/
├── src/
│   ├── components/          # Reusable components
│   │   ├── LayoutSelector.tsx
│   │   ├── AgentSelector.tsx
│   │   └── ComponentShowcase.tsx
│   ├── layouts/             # Layout components
│   │   ├── FullPageLayout.tsx
│   │   ├── SidebarLayout.tsx
│   │   └── SplitLayout.tsx
│   ├── lib/                 # Utilities
│   │   └── utils.ts
│   ├── App.tsx              # Main app component
│   ├── main.tsx             # Entry point
│   └── index.css            # Global styles
├── public/                  # Static assets
├── index.html
├── package.json
├── tailwind.config.js
├── tsconfig.json
└── vite.config.ts
```

## Key Components

### App.tsx

The main application component that manages global state and routing.

```typescript
import { CopilotKit } from "@copilotkit/react-core"

function App() {
  const [layout, setLayout] = useState<LayoutType>('sidebar')
  const [agent, setAgent] = useState<AgentType>('chat')

  return (
    <CopilotKit runtimeUrl={`http://localhost:8000/agent/${agent}`}>
      {/* Layout components */}
    </CopilotKit>
  )
}
```

**Key Features:**
- CopilotKit provider wraps the entire app
- Dynamic runtime URL based on selected agent
- Layout and agent state management

### LayoutSelector

Allows users to switch between different UI layouts.

**Layouts:**
1. **Full Page** - Immersive chat experience
2. **Sidebar** - Chat sidebar with main content
3. **Split** - Side-by-side view

```typescript
<LayoutSelector
  currentLayout={layout}
  onLayoutChange={setLayout}
/>
```

### AgentSelector

Enables switching between different agents.

**Agents:**
1. **Chat Agent** - General conversation
2. **Research Agent** - Web search and analysis
3. **Task Agent** - Planning and execution

```typescript
<AgentSelector
  currentAgent={agent}
  onAgentChange={setAgent}
/>
```

### Layouts

#### FullPageLayout

Full-screen chat interface with agent selector.

```typescript
<FullPageLayout
  agent={agent}
  onAgentChange={setAgent}
/>
```

Features:
- Full-screen CopilotChat component
- Floating agent selector
- Minimal distractions

#### SidebarLayout

Chat sidebar with main content area.

```typescript
<SidebarLayout
  agent={agent}
  onAgentChange={setAgent}
/>
```

Features:
- CopilotSidebar component
- Main content area with showcase
- Default layout

#### SplitLayout

Side-by-side content and chat.

```typescript
<SplitLayout
  agent={agent}
  onAgentChange={setAgent}
/>
```

Features:
- Split-screen design
- Content on left, chat on right
- Responsive grid layout

## CopilotKit Integration

### Setup

```typescript
import { CopilotKit } from "@copilotkit/react-core"
import "@copilotkit/react-ui/styles.css"

<CopilotKit runtimeUrl="http://localhost:8000/agent/chat">
  <YourApp />
</CopilotKit>
```

### Components

#### CopilotChat

Full-featured chat interface.

```typescript
import { CopilotChat } from "@copilotkit/react-ui"

<CopilotChat
  className="h-full"
  labels={{
    title: "Chat Agent",
    initial: "Hello! How can I help you?",
  }}
/>
```

#### CopilotSidebar

Sidebar chat interface.

```typescript
import { CopilotSidebar } from "@copilotkit/react-ui"

<CopilotSidebar
  labels={{
    title: "Chat Agent",
    initial: "Hello! How can I help you?",
  }}
  defaultOpen={true}
  clickOutsideToClose={false}
>
  <YourContent />
</CopilotSidebar>
```

## Styling

### Tailwind CSS

The app uses Tailwind CSS for styling with a custom theme.

**Configuration:**
```javascript
// tailwind.config.js
export default {
  darkMode: ["class"],
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      borderRadius: {
        lg: "var(--radius)",
        md: "calc(var(--radius) - 2px)",
        sm: "calc(var(--radius) - 4px)",
      },
    },
  },
}
```

### CSS Variables

Custom CSS variables for theming:

```css
:root {
  --background: 0 0% 100%;
  --foreground: 222.2 84% 4.9%;
  --primary: 222.2 47.4% 11.2%;
  /* ... more variables */
}

.dark {
  --background: 222.2 84% 4.9%;
  --foreground: 210 40% 98%;
  /* ... dark mode variables */
}
```

### Utility Function

```typescript
import { cn } from './lib/utils'

// Merge classNames with Tailwind
<div className={cn("base-class", condition && "conditional-class")} />
```

## TypeScript Types

### Global Types

```typescript
export type LayoutType = 'fullpage' | 'sidebar' | 'split'
export type AgentType = 'chat' | 'research' | 'task'
```

### Component Props

```typescript
interface LayoutProps {
  agent: AgentType
  onAgentChange: (agent: AgentType) => void
}
```

## Adding New Features

### Adding a New Layout

1. Create layout component in `src/layouts/`:

```typescript
// src/layouts/NewLayout.tsx
export function NewLayout({ agent, onAgentChange }: LayoutProps) {
  return (
    <div>
      <CopilotChat />
    </div>
  )
}
```

2. Update `App.tsx`:

```typescript
export type LayoutType = 'fullpage' | 'sidebar' | 'split' | 'new'

// In renderLayout()
case 'new':
  return <NewLayout agent={agent} onAgentChange={setAgent} />
```

3. Update `LayoutSelector.tsx`:

```typescript
const layouts = [
  // ...
  { type: 'new', icon: <NewIcon />, label: 'New Layout' },
]
```

### Adding a New Component

```typescript
// src/components/NewComponent.tsx
export function NewComponent() {
  return (
    <div className="bg-card border rounded-lg p-6">
      <h3>New Component</h3>
    </div>
  )
}
```

## Environment Variables

Create `.env` file in frontend directory:

```bash
VITE_API_URL=http://localhost:8000
```

Access in code:

```typescript
const apiUrl = import.meta.env.VITE_API_URL
```

## Performance Optimization

### Code Splitting

Vite automatically code-splits:

```typescript
import { lazy, Suspense } from 'react'

const HeavyComponent = lazy(() => import('./HeavyComponent'))

<Suspense fallback={<Loading />}>
  <HeavyComponent />
</Suspense>
```

### Optimization Tips

1. Use `React.memo()` for expensive components
2. Implement virtual scrolling for long lists
3. Optimize images and assets
4. Use lazy loading for routes
5. Minimize bundle size

## Troubleshooting

### Common Issues

**Issue:** CopilotKit styles not loading
```bash
# Solution: Ensure CSS import is present
import "@copilotkit/react-ui/styles.css"
```

**Issue:** CORS errors
```bash
# Solution: Backend needs CORS configuration
# See backend/api/main.py
```

**Issue:** Build errors
```bash
# Solution: Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```

## Testing

### Unit Tests (Future)

```bash
npm run test
```

### E2E Tests (Future)

```bash
npm run test:e2e
```

## Deployment

### Vercel

```bash
npm run build
# Deploy dist/ folder
```

### Netlify

```bash
# Build command: npm run build
# Publish directory: dist
```

### Docker

```dockerfile
FROM node:20-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build
CMD ["npm", "run", "preview"]
```
