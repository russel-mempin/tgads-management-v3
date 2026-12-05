<script setup lang="ts">
import { computed } from 'vue'
import type { PerAccountCollections } from '@/types/performance'
import { formatCurrency } from '@/utils/formatters'

const props = defineProps<{
    data: PerAccountCollections[]
}>()

const totalEndingBalance = computed(() =>
    props.data.reduce(
        (total, account) => total + Number(account.ending_balance),
        0
    )
)
</script>

<template>
    <section class="bg-default flex flex-col border border-default rounded-md">
        <div class="flex items-center justify-between p-4 border-b border-default">
            <p class="font-semibold uppercase text-muted">Accounts</p>
            <p class="font-semibold uppercase text-muted">Total: {{ formatCurrency(totalEndingBalance) }}</p>
        </div>
        <div class="flex gap-4 justify-between p-4">
            <div v-for="account in props.data" class="flex-1 border border-default rounded-md">
                <p class="border-b border-default p-4 bg-elevated rounded-t-md">{{ account.account_name }}</p>
                <div class="px-4 py-2 flex items-center justify-between border-b border-default">
                    <p class="text-xs font-semibold uppercase text-muted">Beginning Balance</p>
                    <p class="text-lg font-semibold" :class="{
                        'text-green-600': Number(account.beginning_balance) !== 0,
                        'text-default': Number(account.beginning_balance) === 0,
                        'text-red-600': Number(account.beginning_balance) < 0
                    }">
                        {{ formatCurrency(Number(account.beginning_balance)) }}
                    </p>
                </div>
                <div class="px-4 py-2 flex items-center justify-between border-b border-default">
                    <p class="text-xs font-semibold uppercase text-muted">Collections</p>
                    <p class="text-lg font-semibold" :class="{
                        'text-green-600': Number(account.collections) !== 0,
                        'text-default': Number(account.collections) === 0
                    }">
                        {{ formatCurrency(Number(account.collections)) }}
                    </p>
                </div>
                <div class="px-4 py-2 flex items-center justify-between border-b border-default">
                    <p class="text-xs font-semibold uppercase text-muted">Deductions</p>
                    <p class="text-lg font-semibold" :class="{
                        'text-red-600': Number(account.deductions) !== 0,
                        'text-default': Number(account.deductions) === 0
                    }">
                        {{ formatCurrency(Number(account.deductions)) }}
                    </p>
                </div>
                <div class="px-4 py-2 flex items-center justify-between border-b border-default">
                    <p class="text-xs font-semibold uppercase text-muted">Transfer In</p>
                    <p class="text-lg font-semibold" :class="{
                        'text-green-600': Number(account.transfer_in) !== 0,
                        'text-default': Number(account.transfer_in) === 0
                    }">
                        {{ formatCurrency(Number(account.transfer_in)) }}
                    </p>
                </div>
                <div class="px-4 py-2 flex items-center justify-between border-b border-default">
                    <p class="text-xs font-semibold uppercase text-muted">Transfer Out</p>
                    <p class="text-lg font-semibold" :class="{
                        'text-red-600': Number(account.transfer_out) !== 0,
                        'text-default': Number(account.transfer_out) === 0
                    }">
                        {{ formatCurrency(Number(account.transfer_out)) }}
                    </p>
                </div>
                <div class="px-4 py-2 flex items-center justify-between bg-accented rounded-b-md">
                    <p class="text-xs font-semibold uppercase text-muted">Ending Balance</p>
                    <p class="text-lg font-semibold" :class="Number(account.ending_balance) < 0 ? 'text-red-600' : ''">
                        {{ formatCurrency(Number(account.ending_balance)) }}
                    </p>
                </div>
            </div>
        </div>
    </section>
</template>