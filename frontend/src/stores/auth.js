import { defineStore } from 'pinia'
import axios from '@/plugins/axios'
import router from '@/router'

export const useAuthStore = defineStore('auth', {
    state: () => ({
        user: null,
        loading: false,
        error: null
    }),
    getters: {
        isAuthenticated: (state) => !!state.user,
        userRole: (state) => state.user?.role
    },
    actions: {
        async login(email, password) {
            this.loading = true
            this.error = null
            try {
                const response = await axios.post('/auth/login', { email, password })
                this.user = response.data.user

                // Redirect based on role (Design Prompt)
                if (this.user.role === 'admin') router.push('/dashboard')
                else if (this.user.role === 'creator') router.push('/dashboard')
                else if (this.user.role === 'reviewer') router.push('/dashboard')
                else router.push('/dashboard') // Default

            } catch (err) {
                this.error = err.response?.data?.error || 'Login failed'
                throw err
            } finally {
                this.loading = false
            }
        },
        async fetchUser() {
            try {
                const response = await axios.get('/auth/me')
                this.user = response.data.user
            } catch (err) {
                this.user = null
            }
        },
        async logout() {
            try {
                await axios.post('/auth/logout')
                this.user = null
                router.push('/login')
            } catch (err) {
                console.error(err)
            }
        }
    }
})
