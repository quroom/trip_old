import { defineConfig } from 'vite';
import path from 'path';
import vue from '@vitejs/plugin-vue';
import { quasar, transformAssetUrls } from '@quasar/vite-plugin';

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [
    vue({
      template: { transformAssetUrls },
    }),

    quasar({
      sassVariables: 'src/quasar-variables.sass',
    }),
  ],
  // base: '/static/',
  // root: './src',
  server: {
    host: true,
    // port: 8000,
    port: 3000,
  },
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src'),
    },
  },
  build: {
    outDir: path.resolve('./dist'),
    assetsDir: '',
    manifest: true,
    emptyOutDir: true,
    rollupOptions: {
      input: {
        main: path.resolve('./index.html'),
      },
      output: {
        assetFileNames: (assetInfo) => {
          var info = assetInfo.name.split('.');
          var extType = info[info.length - 1];
          if (/png|jpe?g|svg|gif|tiff|bmp|ico/i.test(extType)) {
            extType = 'img';
            return `images/[name][extname]`;
          } else if (/woff|woff2/.test(extType)) {
            extType = 'css';
          }
          return `[name]-[hash][extname]`;
        },
        // entryFileNames: "[name].js",
        chunkFileNames: undefined,
      },
    },
  },
  // build: {
  //   outDir: path.resolve('./dist'),
  //   assetsDir: '',
  //   manifest: true,
  //   emptyOutDir: true,
  //   rollupOptions: {
  //     input: {
  //       main: path.resolve('./src/main.js'),
  //     },
  //     output: {
  //       assetFileNames: (assetInfo) => {
  //         var info = assetInfo.name.split('.');
  //         var extType = info[info.length - 1];
  //         if (/png|jpe?g|svg|gif|tiff|bmp|ico/i.test(extType)) {
  //           extType = 'img';
  //           return `images/[name][extname]`;
  //         } else if (/woff|woff2/.test(extType)) {
  //           extType = 'css';
  //         }
  //         return `[name]-[hash][extname]`;
  //       },
  //       // entryFileNames: "[name].js",
  //       chunkFileNames: undefined,
  //     },
  //   },
  // },
});
