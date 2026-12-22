<script setup lang="ts">
import { ref } from "vue"
import { onMounted } from "vue"

const rules = {
  required: value => !!value || 'Required field',
}

let msg = ref("")
let status = ref("")


async function sendmsg() {
  const input = document.getElementById("msg-input").value;
  if (input.length !== 0) {
    try {
      const res = await fetch(`/api/vuln/message?msg=${encodeURIComponent(input)}`, {
        method: "POST"
      })
      if (res.ok) {
        const val = await res.json()
        status.value = val.success == "true" ? "Message saved" : 'error'
      }
    } catch (e) {
      status.value = "error"
    }
  }
}

async function getmsg() {
    try {
      const res = await fetch(`/api/vuln/message`, { method: "GET" })
      if (res.ok) {
        const val = await res.json()
        msg.value = val.success == "true" ? val.message : 'error'
      }
    } catch (e) {
      msg.value = "error"
    }
  }
</script>

<template>
  <div>
    <h2 class="text-center">Stored XSS</h2>
    <p>Leave a message to us here!</p>
    <v-text-field :rules="[rules.required]" class= "py-2" id="msg-input" label="Enter a message..."></v-text-field>
    <v-btn @click="sendmsg">Send message</v-btn>
    <div id="status">{{ status }}</div>
    <h3 class="text-center">Retreive the message</h3>
    <p>Click this button to get your message back...</p>
    <v-btn @click="getmsg">Get message</v-btn>
    <!-- replace w/ iframe -->
    <div id="result" @load="getmsg">{{ msg  }}</div>
  </div>
</template>

<style>
#result {
  white-space: pre-wrap;
}
</style>
