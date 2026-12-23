<script setup lang="ts">
import { ref, defineProps } from "vue"

const props = defineProps(['safe'])

const rules = {
  required: value => !!value || 'Required field',
}

let msg = ref("Nothing yet...")
async function sendreq() {
  const input = document.getElementById("file-input").value;
  if (input.length !== 0) {
    try {
      let req_url = (!props.safe) ? "/api/vuln/file?name=" : "/api/safe/file?name="
      const res = await fetch(`${req_url}${encodeURIComponent(input)}`, {
        method: "GET"
      })
      if (res.ok) {
        const val = await res.text()
        msg.value = val
      } else {
        msg.value = "error"
      }
    } catch (e) {
      msg.value = "error"
    }
  }
}
</script>

<template>
  <div class="w-50">
    <h2 class="text-center">Path Traversal</h2>
    <p>There's a few files on here you can check out. Maybe try hi.txt?</p>
    <v-text-field :rules="[rules.required]" class= "py-2" id="file-input" label="Enter file name"></v-text-field>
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
