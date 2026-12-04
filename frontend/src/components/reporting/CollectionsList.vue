<script setup lang="ts">
// WARN: This component also houses TransactionsTable to display the list of collections.

// Dependency imports
import { computed, ref } from 'vue'
import type { RadioGroupItem } from '@nuxt/ui'
// Type imports
import type { Transaction } from '@/types/transaction'
// Component imports
import { useReferenceStore } from '@/stores/reference'
import { formatCurrency } from '@/utils/formatters'

const referenceStore = useReferenceStore()

const props = defineProps<{
    data: Transaction[]
}>()

// Accounts Choices
const items = computed<RadioGroupItem[]>(() => [
    {
        label: 'All',
        value: 'all',
        class: 'w-30'
    },
    ...referenceStore.accountOptions.map(account => ({
        label: account.name,
        value: account.name,
        class: 'w-30'
    }))
])

const selectedCollectionsAccount = ref<string>('all')
const filteredCollectedList = computed(() => {
    if (selectedCollectionsAccount.value === 'all') {
        return props.data
    }

    return props.data.filter(
        transaction => transaction.account_name === selectedCollectionsAccount.value
    )
})
const totalCollected = computed(() =>
    filteredCollectedList.value.reduce(
        (total, transaction) => total + Number(transaction.amount),
        0
    )
)
</script>

<template>
    <div class="shrink-0 bg-default border border-default rounded-md">
        <div class="p-4 flex items-center justify-between border-b border-default">
            <p class="font-semibold uppercase text-muted">Collections List</p>
            <URadioGroup v-model="selectedCollectionsAccount" size="sm" indicator="hidden" orientation="horizontal"
                variant="table" default-value="Cash" :items="items" />
        </div>
        <div class="max-h-100 overflow-y-auto">
            <TransactionsTable :data="filteredCollectedList" />
        </div>
        <p class="border-t border-default p-4 text-end font-semibold uppercase bg-accented rounded-b-md">Total: {{
            formatCurrency(totalCollected) }}</p>
    </div>
</template>