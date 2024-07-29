<script>
export default {
  name: 'AddHome',
  data() {
    return {
      browser: 'chrome', // 'chrome', 'samsung', 'nomenu
      fullscreen: false,
      chrome_list: [
        {
          name: 1,
          img: '/add-home/chrome/1.png',
        },
        {
          name: 2,
          img: '/add-home/chrome/2.png',
        },
        {
          name: 3,
          img: '/add-home/chrome/3.png',
        },
        {
          name: 4,
          img: '/add-home/chrome/4.png',
        },
      ],
      samsung_list: [
        {
          name: 1,
          img: '/add-home/samsung/1.png',
        },
        {
          name: 2,
          img: '/add-home/samsung/2-1.png',
        },
        {
          name: 3,
          img: '/add-home/samsung/2-2.png',
        },
        {
          name: 4,
          img: '/add-home/samsung/3.png',
        },
        {
          name: 5,
          img: '/add-home/samsung/4.png',
        },
      ],
      nomenu_list: [
        {
          name: 1,
          img: '/add-home/nomenu/1.png',
        },
        {
          name: 2,
          img: '/add-home/nomenu/2.png',
        },
      ],
      slide: 1,
    };
  },
};
</script>
<template>
  <div class="q-pa-md">
    <div class="row q-pb-md">
      <q-btn-toggle
        v-model="browser"
        class="q-mx-auto"
        :options="[
          { label: '크롬', value: 'chrome' },
          { label: '삼성', value: 'samsung' },
          { label: '메뉴가 안보일 때', value: 'nomenu' },
        ]"
        push
        glossy
        toggle-color="primary"
        @click="
          fullscreen = false;
          slide = 1;
        "
      />
    </div>
    <q-carousel
      v-model="slide"
      v-model:fullscreen="fullscreen"
      transition-prev="slide-right"
      transition-next="slide-left"
      arrows
      thumbnails
      control-type="regular"
      control-color="primary"
      height="90vh"
    >
      <template v-if="browser == 'chrome'">
        <template v-for="img in chrome_list" :key="img.name">
          <q-carousel-slide
            height="auto"
            class="uncropped-image"
            :name="img.name"
            :img-src="img.img"
          />
        </template>
      </template>
      <template v-else-if="browser == 'samsung'">
        <template v-for="img in samsung_list" :key="img.name">
          <q-carousel-slide
            height="auto"
            class="uncropped-image"
            :name="img.name"
            :img-src="img.img"
          />
        </template>
      </template>
      <template v-else>
        <template v-for="img in nomenu_list" :key="img.name">
          <q-carousel-slide
            height="auto"
            class="uncropped-image"
            :name="img.name"
            :img-src="img.img"
          />
        </template> </template
      ><template #control>
        <q-carousel-control position="top-left" :offset="[0, 0]">
          <q-btn
            push
            round
            dense
            color="white"
            text-color="primary"
            :icon="fullscreen ? 'fullscreen_exit' : 'fullscreen'"
            @click="fullscreen = !fullscreen"
          />
        </q-carousel-control>
      </template>
    </q-carousel>
  </div>
</template>
<style>
.uncropped-image {
  background-size: contain !important; /* don't crop the image  */
  background-repeat: no-repeat; /* only show the image one time  */
  background-position: top;
}
</style>
