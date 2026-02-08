import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const routes = [
    {
        path: '/login',
        name: 'Login',
        component: () => import('../views/Login.vue'),
        meta: { guest: true }
    },
    {
        path: '/',
        component: () => import('../layouts/DefaultLayout.vue'),
        meta: { requiresAuth: true },
        children: [
            {
                path: '',
                redirect: '/dashboard'
            },
            {
                path: 'dashboard',
                name: 'Dashboard',
                component: () => import('../views/Dashboard.vue')
            },
            {
                path: 'curriculum',
                name: 'Curriculum',
                component: () => import('../views/Curriculum.vue')
            },
            {
                path: 'cards', // Using 'cards' path as per layout link, but mapping to AudioLibrary for now
                name: 'AudioLibrary',
                component: () => import('../views/AudioLibrary.vue')
            },
            {
                path: 'lessons',
                name: 'LessonList',
                component: () => import('../views/LessonList.vue')
            },
            {
                path: 'lessons/new',
                name: 'LessonCreate',
                component: () => import('../views/LessonBuilder.vue')
            },
            {
                path: 'lessons/:id',
                name: 'LessonEditor',
                component: () => import('../views/LessonBuilder.vue')
            },
            {
                path: 'publishing',
                name: 'Publishing',
                component: () => import('../views/Publishing.vue')
            },
            {
                path: 'device',
                name: 'DeviceManager',
                component: () => import('../views/DeviceManager.vue')
            },
            {
                path: 'users',
                name: 'UserManagement',
                component: () => import('../views/UserManagement.vue')
            }
        ]
    }
]

const router = createRouter({
    history: createWebHistory(),
    routes,
})

router.beforeEach(async (to, from, next) => {
    const authStore = useAuthStore()

    if (!authStore.user && !authStore.loading) {
        try {
            await authStore.fetchUser()
        } catch (e) {
            // failed to fetch user
        }
    }

    if (to.matched.some(record => record.meta.requiresAuth)) {
        if (!authStore.isAuthenticated) {
            next({ name: 'Login' })
        } else {
            next()
        }
    } else if (to.matched.some(record => record.meta.guest)) {
        if (authStore.isAuthenticated) {
            next({ name: 'Dashboard' })
        } else {
            next()
        }
    } else {
        next()
    }
})

export default router
