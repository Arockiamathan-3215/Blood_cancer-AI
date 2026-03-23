import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    strictPort: true,
    open: true,
    proxy: {
      // Proxy API requests to your FastAPI backend
      "/predict": "http://127.0.0.1:8000"
    }
  },
  build: {
    outDir: "dist",
    sourcemap: true
  },
  resolve: {
    alias: {
      "@": "/src" // Allows importing like "@/components/Navbar"
    }
  }
});