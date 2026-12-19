<script setup lang="ts">
import { ref } from "vue"

const rules = {
  required: value => !!value || 'Required field',
}

let msg = ref("Nothing yet...")
async function sendCalculate() {
  const input = document.getElementById("calc-input").value;
  if (input.length !== 0) {
    try {
      const res = await fetch(`/api/vuln/calc?input=${encodeURIComponent(input)}`, {
        method: "POST"
      })
      if (res.ok) {
        const val = await res.json()
        msg.value = val.result.replace(/\\n/g, "\n");
      }
    } catch (e) {
      msg.value = "error"
    }
  }
}
</script>

<template>
  <div>
    <h2 class="text-center">Shell Injection</h2>
    <p>Here's a harmless calculator. Enter any expression to calculate it. For example 1+1.</p>
    <v-text-field :rules="[rules.required]" class= "py-2" id="calc-input" label="Enter expression..."></v-text-field>
    <v-btn @click="sendCalculate">Calculate!</v-btn>
    <h3 class="text-center">Calculator Result</h3>
    <div id="result">{{ msg }}</div>
  </div>
</template>

<style>
#result {
  white-space: pre-wrap;
}
</style>
