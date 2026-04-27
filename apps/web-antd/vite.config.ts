import { defineConfig } from '@vben/vite-config';

export default defineConfig(async () => {
  return {
    application: {},
    vite: {
      server: {
        proxy: {
          '/api': {
            changeOrigin: true,
            rewrite: (path) => path.replace(/^\/api/, ''),
            // Nitro mock server (default)
            target: 'http://localhost:5320/api',
            // To use FastAPI backend instead, comment out above and uncomment:
            // target: 'http://localhost:8000',
            // (and remove the rewrite rule)
            ws: true,
          },
        },
      },
    },
  };
});
