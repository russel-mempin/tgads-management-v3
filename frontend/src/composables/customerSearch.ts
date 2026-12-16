import { ref, watch, computed } from 'vue'
import type { Customer } from '@/types/customer'
import { getCustomerNames, getCustomerInfo } from '@/api/customers'

export function useCustomerSearch() {
  const customerNameToSearch = ref('')
  const showCustomerSuggestions = ref(false)
  const customerList = ref<string[]>([])
  const isNewCustomer = ref(false)
  const customerInfo = ref<Customer>({ name: '', contact_no: '', email: '', address: '', id: '' })
  const isLoadingList = ref(false)

  const loadCustomerList = async () => {
    isLoadingList.value = true
    try {
      customerList.value = await getCustomerNames()
    } finally {
      isLoadingList.value = false
    }
  }

  loadCustomerList()

  const filteredCustomers = computed(() => {
    if (!customerNameToSearch.value) return []
    const q = customerNameToSearch.value.toLowerCase()
    return customerList.value.filter((c) => c.toLowerCase().includes(q)).slice(0, 8)
  })
  const handleBlur = () => {
    setTimeout(() => {
      showCustomerSuggestions.value = false
    }, 150)
  }

  let searchRequestId = 0
  const selectCustomerToSearch = async (name: string) => {
    customerNameToSearch.value = name
    showCustomerSuggestions.value = false

    isNewCustomer.value = false

    const requestId = ++searchRequestId
    const data = await getCustomerInfo(name)

    if (requestId !== searchRequestId || !data) return

    customerInfo.value = {
      ...data,
      address: data.address?.trim() || 'N/A',
      contact_no: data.contact_no?.trim() || 'N/A',
      email: data.email?.trim() || 'N/A',
    }
  }
  watch(customerNameToSearch, async (name) => {
    const requestId = ++searchRequestId

    if (!name) {
      customerInfo.value = {
        name: '',
        contact_no: '',
        email: '',
        address: '',
        id: '',
      }
      isNewCustomer.value = false
      return
    }

    // Always synchronize the name first
    customerInfo.value.name = name

    const exists = customerList.value.some(
      (c) => c.toLowerCase() === name.toLowerCase()
    )

    if (exists) {
      isNewCustomer.value = false

      const data = await getCustomerInfo(name)

      if (requestId !== searchRequestId || !data) return

      customerInfo.value = {
        ...data,
        name, // Ensure the selected name is retained
        address: data.address?.trim() || 'N/A',
        contact_no: data.contact_no?.trim() || 'N/A',
        email: data.email?.trim() || 'N/A',
      }
    } else {
      isNewCustomer.value = true
      customerInfo.value = {
        name,
        contact_no: '',
        email: '',
        address: '',
      }
    }
  })

  return {
    customerNameToSearch,
    showCustomerSuggestions,
    customerList,
    isNewCustomer,
    customerInfo,
    filteredCustomers,
    isLoadingList,
    handleBlur,
    selectCustomerToSearch,
  }
}
