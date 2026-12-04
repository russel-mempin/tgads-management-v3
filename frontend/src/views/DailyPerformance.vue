<script setup lang="ts">
import { ref, computed, watch } from 'vue'
import type { TableColumn } from '@nuxt/ui';
import { CalendarDate, parseDate } from '@internationalized/date'

// Component imports
import { formatCurrency } from '@/utils/formatters'
import { getDailyPerformance } from '@/api/performances'
import type { DailyPerformance, PerAccountCollections } from '@/types/performance'
import { MONTHS } from '@/utils/constants'
import CollectionList from '@/components/reporting/CollectionsList.vue'
import ExpensesSection from '@/components/reporting/ExpensesSection.vue'
import JobOrderSalesList from '@/components/reporting/JobOrderSalesList.vue'

// Data Variables
const isLoading = ref(false)
const date = ref(new Date())
const calendarDate = computed({
    get: () => new CalendarDate(
        date.value.getFullYear(),
        date.value.getMonth() + 1,
        date.value.getDate()
    ),
    set: (value) => {
        date.value = new Date(
            value.year,
            value.month - 1,
            value.day
        )
    }
})
const dailyPerformance = ref<DailyPerformance | null>(null)

const selectedMonth = computed(() => date.value.getMonth())
const selectedDay = computed(() => date.value.getDate())
const selectedYear = computed(() => date.value.getFullYear())

const fetchDailyPerformance = async () => {
    isLoading.value = true
    try {
        const data = await getDailyPerformance(selectedYear.value, selectedMonth.value + 1, selectedDay.value)
        dailyPerformance.value = data
    } catch (error) {
        console.error('Error fetching daily performance:', error)
    } finally {
        isLoading.value = false
    }
}

watch(date, () => {
    fetchDailyPerformance()
}, { immediate: true })

const daysInMonth = computed(() =>
    new Date(selectedYear.value, selectedMonth.value + 1, 0).getDate()
)

const updateDate = (part: 'month' | 'day' | 'year', value: number) => {
    const newDate = new Date(date.value)

    if (part === 'month') newDate.setMonth(value)
    if (part === 'year') newDate.setFullYear(value)
    if (part === 'day') newDate.setDate(value)

    date.value = newDate
}

// Accounts Table
const accountsColumns: TableColumn<PerAccountCollections>[] = [
    {
        accessorKey: 'account_name',
        header: 'Account Name',
    },
    {
        accessorKey: 'beginning_balance',
        header: 'Beginning Balance',
        cell: ({ row }) => formatCurrency(Number(row.original.beginning_balance) || 0),
    },
    {
        accessorKey: 'collections',
        header: 'Collections',
        cell: ({ row }) => formatCurrency(Number(row.original.collections) || 0),
    },
    {
        accessorKey: 'deductions',
        header: 'Deductions',
        cell: ({ row }) => formatCurrency(Number(row.original.deductions) || 0),
    },
    {
        accessorKey: 'transfer_in',
        header: 'Transfer In',
        cell: ({ row }) => formatCurrency(Number(row.original.transfer_in) || 0),
    },
    {
        accessorKey: 'transfer_out',
        header: 'Transfer Out',
        cell: ({ row }) => formatCurrency(Number(row.original.transfer_out) || 0),
    },
    {
        accessorKey: 'ending_balance',
        header: 'Ending Balance',
        cell: ({ row }) => formatCurrency(Number(row.original.ending_balance) || 0),
    },
]
</script>

<template>
    <div class="h-full min-h-0 flex flex-col">
        <section class="bg-default border-b border-default shrink-0 flex flex-col">
            <!-- Date Picker-->
            <section class="shrink-0 flex items-center justify-between px-6 py-4 border-b border-default">
                <div class="flex flex-col">
                    <div class="flex items-center gap-3">
                        <!-- Previous Day Button -->
                        <UButton variant="outline" class="rounded-full" @click="updateDate('day', selectedDay - 1)">
                            <UIcon name="i-lucide-chevron-left" size="16" class="text-muted" />
                        </UButton>
                        <UPopover>
                            <UButton variant="ghost" color="neutral" class="p-0 text-2xl font-bold">
                                {{ MONTHS[selectedMonth] }} {{ String(selectedDay).padStart(2, '0') }}, {{ selectedYear
                                }}
                                <UIcon name="i-lucide-calendar-days" class="size-5 ml-2" />
                            </UButton>

                            <template #content>
                                <UCalendar v-model="calendarDate" :month-controls="true" :year-controls="true" />
                            </template>
                        </UPopover>
                        <!-- Next Day Button -->
                        <UButton variant="outline" class="rounded-full" @click="updateDate('day', selectedDay + 1)">
                            <UIcon name="i-lucide-chevron-right" size="16" class="text-muted" />
                        </UButton>
                    </div>
                </div>
                <div class="flex gap-4">
                    <UButton variant="outline" size="lg" class="rounded-full">Today</UButton>
                    <UButton variant="outline" size="lg" class="rounded-full">Yesterday</UButton>
                    <UButton variant="outline" size="lg" class="rounded-full">Same day last week</UButton>
                </div>

            </section>
            <!-- Summary -->
            <section class="shrink-0 grid grid-cols-5 divide-x divide-default">
                <div class="px-6 py-3">
                    <span class="flex items-center gap-4">
                        <UIcon name="i-lucide-banknote-arrow-up" size="24" class="text-muted" />
                        <p class="text-sm font-semibold text-muted uppercase">Collected</p>
                    </span>
                    <p class="text-3xl font-semibold">{{ formatCurrency(Number(dailyPerformance?.collected) || 0)
                        }}</p>
                </div>
                <div class="px-6 py-3">
                    <span class="flex items-center gap-4">
                        <UIcon name="i-lucide-receipt-text" size="24" class="text-muted" />
                        <p class="text-sm font-semibold text-muted uppercase">Expenses</p>
                    </span>
                    <p class="text-3xl font-semibold">{{ formatCurrency(Number(dailyPerformance?.expenses) || 0) }}</p>
                </div>
                <div class="px-6 py-3">
                    <span class="flex items-center gap-4">
                        <UIcon name="i-lucide-banknote" size="24" class="text-muted" />
                        <p class="text-sm font-semibold text-muted uppercase">Net</p>
                    </span>
                    <p class="text-3xl font-semibold">{{ formatCurrency(Number(dailyPerformance?.net) || 0)
                        }}</p>
                </div>
                <div class="px-6 py-3">
                    <span class="flex items-center gap-4">
                        <UIcon name="i-lucide-briefcase-plus" size="24" class="text-muted" />
                        <p class="text-sm font-semibold text-muted uppercase">Job Orders</p>
                    </span>
                    <p class="text-3xl font-semibold">{{ formatCurrency(Number(dailyPerformance?.sales) || 0)
                        }}</p>
                </div>
                <div class="px-6 py-3">
                    <span class="flex items-center gap-4">
                        <UIcon name="i-lucide-credit-card" size="24" class="text-muted" />
                        <p class="text-sm font-semibold text-muted uppercase">Receivables</p>
                    </span>
                    <p class="text-3xl font-semibold">{{ formatCurrency(Number(dailyPerformance?.receivables) || 0) }}
                    </p>
                </div>
            </section>
        </section>
        <div class="flex-1 min-h-0 overflow-y-auto p-6 flex flex-col gap-6">
            <!-- Account Snapshots -->
            <section class="shrink-0 bg-default rounded-md border border-default">
                <p class="p-4 font-semibold uppercase text-muted border-b border-default">Accounts</p>
                <UTable :data="dailyPerformance?.snapshots_of_accounts ?? []" :columns="accountsColumns" />
            </section>
            <CollectionList :data="dailyPerformance?.collected_list ?? []" />
            <ExpensesSection :data="dailyPerformance?.expenses_list ?? []" />
            <JobOrderSalesList :data="dailyPerformance?.job_order_sales ?? []" />
        </div>
    </div>
</template>