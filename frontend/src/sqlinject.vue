<script setup lang="ts">
import { ref, defineProps } from "vue"
import type { Product } from "./Product"

const rules = {
  required: (value: string) => !!value || 'Required field',
}

const props = defineProps(['safe'])

const products = ref<Array<Product>>([])
const input = ref("")

async function search() {
  if (input.value.length !== 0) {
    try {
      const req_url: string = (!props.safe) ? "/api/vuln/shopsearch?name=" : "/api/safe/shopsearch?name="
      const res = await fetch(`${req_url}${encodeURIComponent(input.value)}`, {
        method: "GET"
      })
      if (res.ok) {
        products.value = await res.json()
        console.log(products.value)
      }
    } catch (e) {
      console.log(e)
    }
  }
}
</script>

<template>
  <div class="w-50">
    <h2 class="text-center">SQL Injection</h2>
    <p>Welcome to the store! Search for a product below...</p>
    <v-text-field v-model="input" :rules="[rules.required]" class= "py-2" id="input" label="Search something..."></v-text-field>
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
