import http from './http'

export const getMonthlyPerformanceList = async (year: number) => {
    const res = await http.get(`/performances/${year}`)
    return res.data
}

export const getMonthlyPerformance = async (year: number, month: number) => {
    const res = await http.get(`/performances/${year}/${month}`)
    return res.data
}

export const getDailyPerformance = async (year: number, month: number, day: number) => {
    const formattedDate = [
        year,
        String(month).padStart(2, '0'),
        String(day).padStart(2, '0'),
    ].join('-')
    const res = await http.get(`/performances/daily/${formattedDate}`)
    return res.data
}