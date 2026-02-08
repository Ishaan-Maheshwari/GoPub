<template>
  <v-container>
    <div class="d-flex align-center mb-4">
      <h1 class="text-h4">Publishing & Releases</h1>
      <v-spacer></v-spacer>
      <v-btn color="primary" prepend-icon="mdi-package-variant-closed" @click="createDialog = true">Build New Package</v-btn>
    </div>

    <v-card border flat>
        <v-data-table
            :headers="headers"
            :items="packages"
            :loading="loading"
        >
            <template v-slot:item.status="{ item }">
                <v-chip
                    :color="getStatusColor(item.status)"
                    size="small"
                    class="text-capitalize"
                >
                    {{ item.status }}
                </v-chip>
            </template>

            <template v-slot:item.created_at="{ item }">
                {{ formatDate(item.created_at) }}
            </template>

            <template v-slot:item.actions="{ item }">
                <v-btn 
                    v-if="item.status === 'built'"
                    size="small" 
                    color="success" 
                    variant="tonal" 
                    prepend-icon="mdi-rocket-launch"
                    @click="releasePackage(item)"
                    :loading="releasing === item.id"
                >
                    Release
                </v-btn>
                <v-btn 
                    v-if="item.status === 'released'"
                    size="small" 
                    variant="text" 
                    disabled
                >
                    Current Release
                </v-btn>
            </template>
        </v-data-table>
    </v-card>

    <!-- Create Dialog -->
    <v-dialog v-model="createDialog" max-width="500">
        <v-card>
            <v-card-title>Build New Package</v-card-title>
            <v-card-text>
                <v-text-field
                    v-model="newPackage.name"
                    label="Package Name"
                    placeholder="e.g. Q1 2024 Update"
                ></v-text-field>
                <v-text-field
                    v-model="newPackage.version"
                    label="Version"
                    placeholder="e.g. 1.0.0"
                ></v-text-field>
                <v-alert type="info" variant="tonal" density="compact" class="mt-2">
                    This will bundle all currently <strong>Approved</strong> lessons into a release candidate.
                </v-alert>
            </v-card-text>
            <v-card-actions>
                <v-spacer></v-spacer>
                <v-btn variant="text" @click="createDialog = false">Cancel</v-btn>
                <v-btn color="primary" @click="createPackage" :loading="creating">Build</v-btn>
            </v-card-actions>
        </v-card>
    </v-dialog>
  </v-container>
</template>

<script setup>
import { ref, onMounted, reactive } from 'vue'
import axios from '@/plugins/axios'

const packages = ref([])
const loading = ref(false)
const createDialog = ref(false)
const creating = ref(false)
const releasing = ref(null)

const newPackage = reactive({
    name: '',
    version: ''
})

const headers = [
    { title: 'Version', key: 'version' },
    { title: 'Name', key: 'name' },
    { title: 'Status', key: 'status' },
    { title: 'Created', key: 'created_at' },
    { title: 'Actions', key: 'actions', sortable: false, align: 'end' },
]

const fetchPackages = async () => {
    loading.value = true
    try {
        const res = await axios.get('/publishing/package')
        packages.value = res.data
    } catch (e) {
        console.error(e)
    } finally {
        loading.value = false
    }
}

const createPackage = async () => {
    creating.value = true
    try {
        await axios.post('/publishing/package', newPackage)
        createDialog.value = false
        newPackage.name = ''
        newPackage.version = ''
        fetchPackages()
    } catch (e) {
        console.error(e)
    } finally {
        creating.value = false
    }
}

const releasePackage = async (pkg) => {
    releasing.value = pkg.id
    try {
        await axios.post(`/publishing/package/${pkg.id}/release`)
        fetchPackages()
    } catch (e) {
        console.error(e)
    } finally {
        releasing.value = null
    }
}

const getStatusColor = (status) => {
    if (status === 'released') return 'success'
    if (status === 'built') return 'info'
    return 'grey'
}

const formatDate = (dateStr) => {
    if (!dateStr) return ''
    return new Date(dateStr).toLocaleString()
}

onMounted(() => {
    fetchPackages()
})
</script>
