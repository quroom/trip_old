// FILE: main.js
import axios from 'axios';
import VueAxios from 'vue-axios';
import { createApp } from 'vue';
import { Quasar } from 'quasar';
import { createMemoryHistory, createRouter } from 'vue-router';

// Import Quasar css
import 'quasar/src/css/index.sass';

// Assumes your root component is App.vue
// and placed in same folder as main.js
import App from './App.vue';

const routes = [];

const router = createRouter({
  history: createMemoryHistory(),
  routes,
});
const myApp = createApp(App);
myApp.use(VueAxios, axios);
myApp.use(router);
myApp.provide('axios', myApp.config.globalProperties.axios); // provide 'axios'

myApp.use(Quasar, {
  plugins: {}, // import Quasar plugins and add here
});

// Assumes you have a <div id="app"></div> in your index.html
myApp.mount('#app');
