<script setup>
import { ref } from "vue";
const props = defineProps(["row", "headers", "label", "isMobile"]);
const active = ref(false);
</script>

<template>
  <template v-if="isMobile">
    <td class="place_name">
      <slot name="prepend_mobile"></slot>
      <a
        v-if="label == '호남아이랑' && row[7]"
        class="text-blue-400"
        :href="row[7]"
        target="_blank"
      >
        {{ `(${row[0]})${row[1]}` }}
      </a>
      <a
        v-else-if="label == '키즈문화' && row[0]"
        class="text-blue-400"
        :href="row[5]"
        target="_blank"
      >
        {{ `${row[0]}` }}
      </a>
      <template v-else-if="label == '보드게임'">
        <a
          v-if="row[0] && row[4]"
          class="text-blue-400"
          :href="row[4]"
          target="_blank"
        >
          {{ `${row[0]}` }}
        </a>
        <span v-else> {{ row[0] }} </span>
      </template>
      <span v-else> {{ `(${row[0]})${row[1]}` }} </span>
    </td>
    <template v-if="label == '키즈문화'">
      <td>
        {{ row[1] }}
      </td>
      <td
        v-show="index > 1 && index != 5"
        :data-label="headers[index]"
        v-for="(el, index) in row"
      >
        {{ row[index] ? row[index] : "-" }}
      </td>
    </template>
    <template v-else-if="label == '보드게임'">
      <td
        v-show="index > 0 && index != 4"
        :data-label="headers[index]"
        v-for="(el, index) in row"
      >
        {{ row[index] }}
      </td>
    </template>
    <template v-else>
      <td>
        {{ row[2] ? row[2] : "-" }}
      </td>
      <td
        v-show="index > 2 && active && index != 7"
        :data-label="headers[index]"
        v-for="(el, index) in row"
      >
        {{ row[index] ? row[index] : "-" }}
      </td>
      <a
        v-if="label != '유아숲' && row.length > 2"
        href="#"
        @click="active = !active"
      >
        <div class="down-Arrow text-center" v-show="!active">&#9660;</div>
        <div class="up-Arrow text-center" v-show="active">&#9650;</div>
      </a>
    </template>
  </template>
  <template v-else>
    <slot name="prepend"></slot>
    <template v-if="label == '키즈문화'">
      <td :data-label="headers[0]">
        <a v-if="row[5]" :href="row[5]" target="_blank">
          {{ row[0] }}
        </a>
        <span v-else>{{ row[0] }}</span>
      </td>
      <template v-for="(header, index) in headers">
        <td v-if="index != 0 && index != 5" :data-label="header">
          {{ row[index] }}
        </td>
      </template>
    </template>
    <template v-else-if="label == '보드게임'">
      <td :data-label="headers[0]">
        <a v-if="row[4]" :href="row[4]" target="_blank">
          {{ row[0] }}
        </a>
        <span v-else>{{ row[0] }}</span>
      </td>
      <template v-for="(header, index) in headers">
        <td v-if="index != 0 && index != 4" :data-label="header">
          {{ row[index] }}
        </td>
      </template>
    </template>
    <template v-else>
      <td :data-label="headers[1]">
        <a v-if="row[7]" :href="row[7]" target="_blank">
          {{ row[1] }}
        </a>
        <span v-else>{{ row[1] }}</span>
      </td>
      <template v-for="(header, index) in headers">
        <td v-if="index != 1 && index != 7" :data-label="header">
          {{ row[index] }}
        </td>
      </template>
    </template>
  </template>
</template>
<style>
.place_name {
  padding-left: 20px;
  position: relative;
}
</style>
