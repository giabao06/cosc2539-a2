<script setup lang="ts">
import { ref, defineProps } from "vue"

const props = defineProps(['safe'])

const rules = {
  required: (value: string) => !!value || 'Required field',
}

const input = ref("")

const msg = ref("Nothing yet...")
async function sendreq() {
  if (input.value.length !== 0) {
    try {
      const req_url: string = (!props.safe) ? "/api/vuln/file?name=" : "/api/safe/file?name="
      const res = await fetch(`${req_url}${encodeURIComponent(input.value)}`, {
        method: "GET"
      })
      if (res.ok) {
        const val = await res.text()
        msg.value = val
      } else {
        msg.value = "error"
      }
    } catch (e: unknown) {
      msg.value = "error"
      console.log(e)
    }
  }
}
</script>

<template>
  <div class="w-50">
    <h2 class="text-center">Path Traversal</h2>
    <p>There's a few files on here you can check out. Maybe try hi.txt?</p>
    <v-text-field v-model="input" :rules="[rules.required]" class= "py-2" id="file-input" label="Enter file name"></v-text-field>
    <v-btn @click="sendreq">See that file</v-btn>
    <h3 class="text-center">File content</h3>
    <div id="result">{{ msg }}</div>
  </div>
</template>

<style>
#result {
  white-space: pre-wrap;
}
</style>
