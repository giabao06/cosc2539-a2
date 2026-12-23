<script setup lang="ts">
import { ref, defineProps } from "vue"
const rules = {
  required: (value: string) => !!value || 'Required field',
}

const props = defineProps(['safe'])

const status = ref("")
const show = ref(false)
const count = ref(1)
const input = ref("")

async function sendmsg() {
  if (input.value.length !== 0) {
    try {
      const req_url: string = (!props.safe) ? "/api/vuln/message?msg=" : "/api/safe/message?msg="
      const res = await fetch(`${req_url}${encodeURIComponent(input.value)}`, {
        method: "POST"
      })
      if (res.ok) {
        const val = await res.json()
        status.value = val.success == "true" ? "Message saved" : 'error'
      } else {
        status.value = "error"
      }
    } catch (e) {
      status.value = "error"
    }
  }
}

async function reloadframe(){
  show.value=true; count.value++
}

</script>

<template>
  <div class="w-50">
    <h2 class="text-center">Stored XSS</h2>
    <p>Leave a message to us here!</p>
    <v-text-field v-model="input" :rules="[rules.required]" class= "py-2" id="msg-input" label="Enter a message..."></v-text-field>
    <v-btn @click="sendmsg">Send message</v-btn>
    <div id="status">{{ status }}</div>
    <h3 class="text-center">Retreive the message</h3>
    <p>Click this button to get your message back...</p>
    <v-btn @click=reloadframe>Get message</v-btn>
    <div id="result" class="py-10" v-if=show>
        <iframe v-if="!props.safe" :key="count" src="/api/vuln/message"></iframe>
        <iframe v-if="props.safe" :key="count" src="/api/safe/message"></iframe>
    </div>
  </div>
</template>

<style>
#result {
  white-space: pre-wrap;
}
</style>
