<script setup lang="ts">
// WARN: This component also houses ExpenseTable to display the list of expenses and ExpensePieChart to display the expenses by category.

// Dependency imports
import { ref, computed } from 'vue'
import type { RadioGroupItem } from '@nuxt/ui'
// Type imports
import type { Expense } from '@/types/expense'
// Component imports
import { useReferenceStore } from '@/stores/reference'
import { formatCurrency } from '@/utils/formatters'

const referenceStore = useReferenceStore()

const props = defineProps<{
    data: Expense[]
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
const selectedExpensesAccount = ref<string>('all')
const filteredExpenseList = computed(() => {
    if (selectedExpensesAccount.value === 'all') {
        return props.data
    }

    return props.data.filter(
        expense => expense.account_name === selectedExpensesAccount.value
    )
})
const totalExpense = computed(() =>
    filteredExpenseList.value.reduce(
        (total, expense) => total + Number(expense.amount),
        0
    )
)
</script>

<template>
    <div class="shrink-0 flex gap-6">
        <div class="bg-default flex-1 min-h-0 flex flex-col border border-default rounded-md">
            <!-- Header -->
            <div class="shrink-0 p-4 flex items-center justify-between border-b border-default">
                <p class="font-semibold uppercase text-muted">Expense List</p>
                <URadioGroup v-model="selectedExpensesAccount" size="sm" indicator="hidden" orientation="horizontal"
                    variant="table" default-value="Cash" :items="items" />
            </div>

            <!-- Scrollable Table -->
            <div class="flex-1 min-h-0 overflow-y-auto">
                <ExpenseTable :expense="filteredExpenseList" />
            </div>

            <!-- Footer: Always at the bottom -->
            <p class="shrink-0 border-t border-default p-4 text-end font-semibold uppercase bg-accented rounded-b-md">
                Total: {{ formatCurrency(totalExpense) }}
            </p>
        </div>
        <div class="bg-default border border-default rounded-md flex flex-col">
            <p class="p-4 font-semibold uppercase text-muted border-b border-default">Expenses By Category</p>
            <div class="flex-1">
                <ExpensePieChart :data="filteredExpenseList" />
            </div>
        </div>
    </div>
</template>