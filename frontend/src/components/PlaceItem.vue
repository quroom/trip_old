<script setup>
import { ref } from 'vue';
const props = defineProps({
  headers: {
    type: Array,
    required: true,
  },
  row: {
    type: Array,
    required: true,
  },
  label: {
    type: String,
    required: true,
  },
  isMobile: {
    type: Boolean,
    required: true,
  },
});
const active = ref(false);
const link_index = props.headers.findIndex((el) => el === '링크');
console.log(link_index);
</script>

<template>
  <template v-if="isMobile">
    <td v-if="label !== 'sns정보'" class="place_name">
      <slot name="prepend_mobile"></slot>
      <a
        v-if="label == '키즈문화' && row[0]"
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
      <a
        v-else-if="link_index && row[link_index]"
        class="text-blue-400"
        :href="row[link_index]"
        target="_blank"
      >
        {{ `(${row[0]})${row[1]}` }}
      </a>
      <span v-else> {{ `(${row[0]})${row[1]}` }} </span>
    </td>

    <template v-if="label == '키즈문화'">
      <td>
        {{ row[1] }}
      </td>
      <td
        v-for="(el, index) in row"
        v-show="index > 1 && index != link_index"
        :key="index"
        :data-label="headers[index]"
      >
        {{ row[index] ? row[index] : '-' }}
      </td>
    </template>

    <template v-else-if="label == '보드게임'">
      <td
        v-for="(el, index) in row"
        v-show="index > 0 && index != link_index"
        :key="index"
        :data-label="headers[index]"
      >
        {{ row[index] }}
      </td>
    </template>
    <template v-else-if="label == 'sns정보'">
      <td
        v-for="(el, index) in row"
        v-show="active || index < 5"
        :key="index"
        :data-label="headers[index]"
      >
        <span v-if="headers[index] == '작성일'">
          {{ row[index] ? new Date(row[index]).toLocaleDateString() : '-' }}
        </span>
        <span
          v-else-if="headers[index] && headers[index].indexOf('링크') == -1"
        >
          {{ row[index] ? row[index] : '-' }}
        </span>
        <a v-else-if="row[index]" :href="row[index]" target="_blank">링크</a>
        <span v-else>-</span>
      </td>

      <td>
        <a href="#" @click="active = !active">
          <div v-show="!active" class="down-Arrow text-center">&#9660;</div>
          <div v-show="active" class="up-Arrow text-center">&#9650;</div>
        </a>
      </td>
    </template>

    <template v-else>
      <td
        v-for="(el, index) in row"
        v-show="index != link_index"
        :key="index"
        :data-label="headers[index]"
      >
        <span v-if="headers[index] == '작성일'">
          {{ row[index] ? new Date(row[index]).toLocaleDateString() : '-' }}
        </span>
        <span
          v-else-if="headers[index] && headers[index].indexOf('링크') == -1"
        >
          {{ row[index] ? row[index] : '-' }}
        </span>
        <a v-else-if="row[index]" :href="row[index]" target="_blank">링크</a>
        <span v-else>-</span>
      </td>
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
        <td
          v-if="index != 0 && index != link_index"
          :key="index"
          :data-label="header"
        >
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
        <td
          v-if="index != 0 && index != link_index"
          :key="index"
          :data-label="header"
        >
          {{ row[index] }}
        </td>
      </template>
    </template>

    <template v-else-if="label == 'sns정보'">
      <template v-for="(header, index) in headers" :key="index">
        <td :data-label="header">
          <span v-if="headers[index] == '작성일'">
            {{ row[index] ? new Date(row[index]).toLocaleDateString() : '-' }}
          </span>
          <span v-else-if="header.indexOf('링크') == -1">
            {{ row[index] }}
          </span>
          <a v-else-if="row[index]" :href="row[index]" target="_blank">링크</a>
          <span v-else>-</span>
        </td>
      </template>
    </template>

    <template v-else>
      <td :data-label="headers[0]">
        {{ row[0] }}
      </td>
      <td :data-label="headers[1]">
        <a v-if="row[link_index]" :href="row[link_index]" target="_blank">
          {{ row[1] }}
        </a>
        <span v-else>{{ row[1] }}</span>
      </td>
      <template v-for="(header, index) in headers">
        <td
          v-if="link_index != index && index > 1"
          :key="index"
          :data-label="header"
        >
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
