import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { aiIndex, VERSION } from './ai-index'

export default defineConfig({
  plugins: [react(), aiIndex()],
  define: { __VERSION__: JSON.stringify(VERSION) },
  server: { port: 5190 },
})
