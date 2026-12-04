<script setup lang="ts">
// Dependency imports
import { ref, computed, h } from 'vue'
import type { TableColumn, RadioGroupItem } from '@nuxt/ui'
// Type imports
import type { JobOrderSales } from '@/types/performance'
// Component imports
import { formatDate, formatCurrency } from '@/utils/formatters'

const props = defineProps<{
    data: JobOrderSales[]
}>()

// Data Controls
const salesItems = ref<RadioGroupItem[]>([
    {
        label: 'All',
        value: 'all',
        class: 'w-36'
    },
    {
        label: 'Receivables',
        value: 'receivables',
        class: 'w-36'
    },
    {
        label: 'No Balance',
        value: 'no-balance',
        class: 'w-36'
    },
    {
        label: 'Overpaid',
        value: 'overpaid',
        class: 'w-36'
    }
])
const selectedSalesMode = ref<string>('all')
const filteredSalesList = computed(() => {
    if (selectedSalesMode.value === 'receivables') {
        return props.data.filter(
            job => Number(job.balance) > 0
        )
    }
    else if (selectedSalesMode.value === 'no-balance') {
        return props.data.filter(
            job => Number(job.balance) === 0
        )
    }
    else if (selectedSalesMode.value === 'overpaid') {
        return props.data.filter(
            job => Number(job.balance) < 0
        )
    }
    return props.data
})

const totalSales = computed(() =>
    props.data.reduce(
        (total, job) => total + Number(job.total_due),
        0
    )
)
const totalReceivables = computed(() =>
    props.data
        .filter(job => Number(job.balance) > 0)
        .reduce((total, job) => total + Number(job.balance), 0)
)
const jobsWithoutBalance = computed(() =>
    props.data.filter(
        job => Number(job.balance) === 0
    ).length
)
const totalOverpayments = computed(() =>
    props.data
        .filter(job => Number(job.balance) < 0)
        .reduce((total, job) => total + Math.abs(Number(job.balance)), 0)
)

const salesColumns: TableColumn<JobOrderSales>[] = [
    {
        header: '#',
        cell: ({ row }) => row.index + 1,
    },
    {
        accessorKey: 'jo_number',
        header: 'JO Number',
    },
    {
        accessorKey: 'customer_name',
        header: 'Customer Name',
        cell: ({ row }) => row.getValue('customer_name') || 'Walk-in',
    },
    {
        accessorKey: 'date_received',
        header: 'Date Received',
        cell: ({ row }) => `${formatDate(row.getValue('date_received'))}`
    },
    {
        accessorKey: 'total_due',
        header: 'Total Due',
        cell: ({ row }) => `${formatCurrency(row.getValue('total_due'))}`
    },
    {
        accessorKey: 'total_paid',
        header: 'Total Paid',
        cell: ({ row }) => `${formatCurrency(row.getValue('total_paid'))}`
    },
    {
        accessorKey: 'balance',
        header: 'Balance',
        cell: ({ row }) => {
            const balance = Number(row.getValue('balance'))

            return h(
                'span',
                {
                    class: balance === 0
                        ? 'text-green-600'
                        : balance < 0
                            ? 'text-yellow-600'
                            : 'text-red-600'
                },
                formatCurrency(balance)
            )
        },
    },
]
</script>

<template>
    <div class="bg-default border border-default rounded-md">
        <div class="p-4 flex items-center justify-between border-b border-default">
            <p class="font-semibold uppercase text-muted">Job Order Sales List</p>
            <URadioGroup v-model="selectedSalesMode" size="xs" indicator="hidden" orientation="horizontal"
                variant="table" default-value="All" :items="salesItems" />
        </div>
        <div class="max-h-100 overflow-y-auto">
            <UTable :data="filteredSalesList" :columns="salesColumns" />
        </div>
        <div class="border-t border-default p-4 bg-elevated rounded-b-md grid grid-cols-4">
            <div>
                <p class="font-semibold text-sm uppercase">Sales</p>
                <p>{{ formatCurrency(totalSales) }}</p>
            </div>
            <div>
                <p class="font-semibold text-sm uppercase">Receivables</p>
                <p>{{ formatCurrency(totalReceivables) }}</p>
            </div>
            <div>
                <p class="font-semibold text-sm uppercase">0 Balance Jobs</p>
                <p>{{ jobsWithoutBalance }} jobs</p>
            </div>
            <div>
                <p class="font-semibold text-sm uppercase">Overpaid</p>
                <p>{{ formatCurrency(totalOverpayments) }}</p>
            </div>
        </div>
    </div>
</template>