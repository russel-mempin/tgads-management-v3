<script setup lang="ts">
import { ref, computed } from 'vue'
import { formatCurrency } from '@/utils/formatters'

const date = ref(new Date())

const selectedMonth = computed(() => date.value.getMonth())
const selectedDay = computed(() => date.value.getDate())
const selectedYear = computed(() => date.value.getFullYear())

const months = [
    'January', 'February', 'March', 'April',
    'May', 'June', 'July', 'August',
    'September', 'October', 'November', 'December',
]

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

</script>

<template>
    <div class="h-full min-h-0 flex flex-col">
        <!-- Date Picker-->
        <section class="shrink-0 mt-6 px-6 flex items-center justify-between">
            <div class="flex flex-col">
                <p class="font-semibold text-xs uppercase text-muted">Viewing Records for</p>
                <div class="flex items-center gap-3">
                    <UPopover>
                        <UButton variant="ghost" color="neutral" class="p-0 text-2xl font-bold uppercase">
                            {{ months[selectedMonth] }}
                        </UButton>

                        <template #content>
                            <div class="grid grid-cols-3 gap-1 p-2">
                                <UButton v-for="(month, index) in months" :key="month"
                                    :variant="selectedMonth === index ? 'solid' : 'ghost'"
                                    @click="updateDate('month', index)">
                                    {{ month.slice(0, 3) }}
                                </UButton>
                            </div>
                        </template>
                    </UPopover>

                    <UPopover>
                        <UButton variant="ghost" color="neutral" class="p-0 text-2xl font-bold">
                            {{ String(selectedDay).padStart(2, '0') }} ,
                        </UButton>

                        <template #content>
                            <div class="grid grid-cols-7 gap-1 p-2">
                                <UButton v-for="day in daysInMonth" :key="day"
                                    :variant="selectedDay === day ? 'solid' : 'ghost'" @click="updateDate('day', day)">
                                    {{ day }}
                                </UButton>
                            </div>
                        </template>
                    </UPopover>

                    <UPopover>
                        <UButton variant="ghost" color="neutral" class="p-0 text-2xl font-bold">
                            {{ selectedYear }}
                        </UButton>

                        <template #content>
                            <div class="grid grid-cols-3 gap-1 p-2">
                                <UButton v-for="year in Array.from({ length: 21 }, (_, i) => 2016 + i)" :key="year"
                                    :variant="selectedYear === year ? 'solid' : 'ghost'"
                                    @click="updateDate('year', year)">
                                    {{ year }}
                                </UButton>
                            </div>
                        </template>
                    </UPopover>
                </div>
            </div>
            <div class="flex gap-4">
                <UButton variant="outline" class="rounded-full">Today</UButton>
                <UButton variant="outline" class="rounded-full">Yesterday</UButton>
                <UButton variant="outline" class="rounded-full">Same day last week</UButton>
            </div>
        </section>
        <!-- Collected, Expenses Cards -->
        <section class="shrink-0 mt-6 px-6 grid grid-cols-5 gap-6">
            <div class="bg-default p-4 rounded-md border border-default">
                <p class="text-sm font-semibold text-muted uppercase">Collected</p>
                <p class="my-2 text-4xl font-semibold">{{ formatCurrency(99999) }}</p>
                <p class="text-sm text-muted">Payments received today</p>
            </div>
            <div class="bg-default p-4 rounded-md border border-default">
                <p class="text-sm font-semibold text-muted uppercase">Expenses</p>
                <p class="my-2 text-4xl font-semibold">{{ formatCurrency(99999) }}</p>
                <p class="text-sm text-muted">Across all categories</p>
            </div>
            <div class="bg-default p-4 rounded-md border border-default">
                <p class="text-sm font-semibold text-muted uppercase">Net</p>
                <p class="my-2 text-4xl font-semibold">{{ formatCurrency(99999) }}</p>
                <p class="text-sm text-muted">Collected minus expenses</p>
            </div>
            <div class="bg-default p-4 rounded-md border border-default">
                <p class="text-sm font-semibold text-muted uppercase">Sales</p>
                <p class="my-2 text-4xl font-semibold">{{ formatCurrency(99999) }}</p>
                <p class="text-sm text-muted">Job Orders worth + Misc Sales</p>
            </div>
            <div class="bg-default p-4 rounded-md border border-default">
                <p class="text-sm font-semibold text-muted uppercase">Receivables</p>
                <p class="my-2 text-4xl font-semibold">{{ formatCurrency(99999) }}</p>
                <p class="text-sm text-muted">As of end of date</p>
            </div>
        </section>
        <!-- Account Snapshots -->
        <section class="shrink-0 mt-6 mx-6 bg-default rounded-md border border-default">
            <p class="p-4 font-semibold uppercase text-muted">Accounts</p>
            <UTable />
        </section>
    </div>
</template>