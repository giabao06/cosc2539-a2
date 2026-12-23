<script setup lang="ts">
import { ref, computed, type Component } from 'vue'
import 'vuetify/styles'
import Sqlinject from './sqlinject.vue';
import Shellinject from './shellinject.vue';
import Xss from './xss.vue';
import Pathtraversal from './pathtraversal.vue';

const safe = ref<boolean>(false)
const routes: Record<string, Component> = {
  '/sqli': Sqlinject,
  '/shelli': Shellinject,
  '/xss': Xss,
  '/patht': Pathtraversal
}

const currPath = ref(window.location.hash)

window.addEventListener('hashchange', () => {
  currPath.value = window.location.hash
})

const currView = computed(() => {
  return routes[currPath.value.slice(1) || '/']
})
</script>

<template>
  <div id="head" class="justify-center">
    <h1 class="text-center">COSC2539 Assignment 2 Demo App</h1>
    <div class = "d-flex align-middle justify-center">
      <v-switch
        v-model="safe"
        label="Use safe endpoints"
        >
      </v-switch>
    </div>
    <div class="d-flex align-middle justify-center">
      <a href="#/sqli" class="mx-1"><v-btn>SQL Injection</v-btn></a>
      <a href="#/xss" class="mx-1"><v-btn>Stored XSS</v-btn></a>
      <a href="#/shelli" class="mx-1"><v-btn>Shell Injection</v-btn></a>
      <a href="#/patht" class="mx-1"><v-btn>Path Traversal</v-btn></a>
    </div>
  </div>
<div id="main-content" class="d-flex align-middle justify-center">
  <component :is="currView" :safe="safe" />
</div>
</template>

<style scoped>

</style>
