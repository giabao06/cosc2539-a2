<script setup lang="ts">
import { ref, defineProps } from "vue"
const rules = {
  required: value => !!value || 'Required field',
}

const props = defineProps(['safe'])

const products = ref([])

async function search() {
  const input = document.getElementById("input").value;
  if (input.length !== 0) {
    try {
      let req_url = (!props.safe) ? "/api/vuln/shopsearch?name=" : "/api/safe/shopsearch?name="
      const res = await fetch(`${req_url}${encodeURIComponent(input)}`, {
        method: "GET"
      })
      if (res.ok) {
        products.value = await res.json()
        console.log(products.value)
      }
    } catch (e) {
      status.value = "error"
    }
  }
}
</script>

<template>
  <div class="w-50">
    <h2 class="text-center">SQL Injection</h2>
    <p>Welcome to the store! Search for a product below...</p>
    <v-text-field :rules="[rules.required]" class= "py-2" id="input" label="Search something..."></v-text-field>
    <v-btn @click="search">Search!</v-btn>
    <h3 class="text-center">Items</h3>
    <div>
      <v-list lines="one" v-if="products.length > 0">
        <v-list-item
          v-for="item in products"
          :key="item.prod_name"
          :title="item.prod_name"
          :subtitle="`Price: ${item.prod_price}`"
          class="my-2">
          </v-list-item>
      </v-list>
    </div>
  </div>
</template>
