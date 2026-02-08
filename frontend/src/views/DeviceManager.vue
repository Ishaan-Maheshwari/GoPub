<template>
  <v-container>
    <div class="d-flex align-center mb-4">
      <h1 class="text-h4">Device Manager</h1>
      <v-spacer></v-spacer>
      <v-btn icon="mdi-refresh" @click="fetchDevices" :loading="loading"></v-btn>
    </div>

    <v-row>
        <v-col cols="12" md="4" v-for="device in devices" :key="device.id">
            <v-card border flat>
                <v-card-item>
                    <template v-slot:prepend>
                        <v-icon 
                            :color="device.status === 'online' ? 'success' : 'grey'"
                            icon="mdi-raspberry-pi"
                            size="large"
                        ></v-icon>
                    </template>
                    <v-card-title>{{ device.serial_number }}</v-card-title>
                    <v-card-subtitle>Firmware: {{ device.firmware_ver || 'N/A' }}</v-card-subtitle>
                </v-card-item>
                
                <v-card-text>
                    <div class="d-flex justify-space-between mb-2">
                        <span class="text-caption text-grey">Status</span>
                        <v-chip size="x-small" :color="device.status === 'online' ? 'success' : 'grey'" label class="text-uppercase">
                            {{ device.status }}
                        </v-chip>
                    </div>
                    <div class="d-flex justify-space-between">
                        <span class="text-caption text-grey">Last Synced</span>
                        <span class="text-caption">{{ formatDate(device.last_synced) }}</span>
                    </div>
                </v-card-text>
                
                <v-divider></v-divider>
                
                <v-card-actions>
                    <v-btn color="primary" variant="text" block>View Logs</v-btn>
                </v-card-actions>
            </v-card>
        </v-col>
        
        <v-col cols="12" v-if="devices.length === 0 && !loading">
            <v-alert type="info" variant="tonal" class="text-center">
                No devices registered. Devices appear here when they first sync.
            </v-alert>
        </v-col>
    </v-row>
  </v-container>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from '@/plugins/axios'

const devices = ref([])
const loading = ref(false)

const fetchDevices = async () => {
    loading.value = true
    try {
        const res = await axios.get('/publishing/device')
        devices.value = res.data
    } catch (e) {
        console.error(e)
    } finally {
        loading.value = false
    }
}

const formatDate = (dateStr) => {
    if (!dateStr) return 'Never'
    return new Date(dateStr + 'Z').toLocaleString() // Assume UTC from backend
}

onMounted(() => {
    fetchDevices()
})
</script>
