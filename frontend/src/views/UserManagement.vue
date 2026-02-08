<template>
  <v-container>
    <div class="d-flex align-center mb-4">
      <h1 class="text-h4">User Management</h1>
      <v-spacer></v-spacer>
      <v-btn color="primary" prepend-icon="mdi-account-plus" @click="createDialog = true">Add User</v-btn>
    </div>

    <v-card border flat>
        <v-data-table
            :headers="headers"
            :items="users"
            :loading="loading"
        >
            <template v-slot:item.role="{ item }">
                <v-chip size="small" :color="getRoleColor(item.role)" class="text-capitalize">{{ item.role }}</v-chip>
            </template>
            
            <template v-slot:item.created_at="{ item }">
                {{ new Date(item.created_at).toLocaleDateString() }}
            </template>

            <template v-slot:item.actions="{ item }">
                <v-btn 
                    icon="mdi-delete" 
                    size="small" 
                    variant="text" 
                    color="error" 
                    @click="deleteUser(item)"
                    :disabled="item.id === currentUser.id"
                ></v-btn>
            </template>
        </v-data-table>
    </v-card>

    <!-- Create Dialog -->
    <v-dialog v-model="createDialog" max-width="500">
        <v-card>
            <v-card-title>Add New User</v-card-title>
            <v-card-text>
                <v-form @submit.prevent="createUser">
                    <v-text-field v-model="newUser.name" label="Name" required></v-text-field>
                    <v-text-field v-model="newUser.email" label="Email" type="email" required></v-text-field>
                    <v-text-field v-model="newUser.password" label="Password" type="password" required></v-text-field>
                    <v-select 
                        v-model="newUser.role" 
                        :items="['admin', 'creator', 'reviewer', 'publisher', 'operator']" 
                        label="Role" 
                        required
                    ></v-select>
                </v-form>
            </v-card-text>
            <v-card-actions>
                <v-spacer></v-spacer>
                <v-btn variant="text" @click="createDialog = false">Cancel</v-btn>
                <v-btn color="primary" @click="createUser" :loading="creating">Create</v-btn>
            </v-card-actions>
        </v-card>
    </v-dialog>
  </v-container>
</template>

<script setup>
import { ref, onMounted, reactive, computed } from 'vue'
import axios from '@/plugins/axios'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()
const currentUser = computed(() => authStore.user)

const users = ref([])
const loading = ref(false)
const createDialog = ref(false)
const creating = ref(false)

const newUser = reactive({
    name: '',
    email: '',
    password: '',
    role: 'creator'
})

const headers = [
    { title: 'Name', key: 'name' },
    { title: 'Email', key: 'email' },
    { title: 'Role', key: 'role' },
    { title: 'Joined', key: 'created_at' },
    { title: 'Actions', key: 'actions', sortable: false, align: 'end' },
]

const fetchUsers = async () => {
    loading.value = true
    try {
        const res = await axios.get('/auth/users')
        users.value = res.data
    } catch (e) {
        console.error(e)
    } finally {
        loading.value = false
    }
}

const createUser = async () => {
    creating.value = true
    try {
        await axios.post('/auth/users', newUser)
        createDialog.value = false
        // Reset form
        newUser.name = ''
        newUser.email = ''
        newUser.password = ''
        newUser.role = 'creator'
        fetchUsers()
    } catch (e) {
        console.error(e)
        // Handle error (e.g. show toast)
    } finally {
        creating.value = false
    }
}

const deleteUser = async (user) => {
    if (!confirm(`Are you sure you want to delete ${user.name}?`)) return
    
    try {
        await axios.delete(`/auth/users/${user.id}`)
        fetchUsers()
    } catch (e) {
        console.error(e)
    }
}

const getRoleColor = (role) => {
    const map = {
        admin: 'purple',
        creator: 'blue',
        publisher: 'green',
        reviewer: 'orange',
        operator: 'grey'
    }
    return map[role] || 'grey'
}

onMounted(() => {
    fetchUsers()
})
</script>
